"""Окно Portabilizer Launcher на Qt: те же вкладки и действия, что в старом окне (launcher.gui),
оформление как в Portabilizer (темы, фон, прозрачность, размер). Вся логика - в launcher.Model."""
import base64
import json
import math
import os
import sys
import threading
import time
import webbrowser
from pathlib import Path

from PySide6.QtCore import QObject, QPointF, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QIcon, QImage, QPainter, QPixmap, QRadialGradient
from PySide6.QtWidgets import (QApplication, QButtonGroup, QCheckBox, QColorDialog, QComboBox, QFileDialog, QFrame,
                               QGridLayout, QHBoxLayout, QHeaderView, QInputDialog, QLabel, QLineEdit, QListWidget,
                               QListWidgetItem, QMenu, QMessageBox, QPlainTextEdit, QProgressBar, QPushButton,
                               QRadioButton, QSlider, QTabWidget, QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget)

import launcher as L
import pz_core as C
import pz_icons
import pz_qt_anim as QA
import pz_qt_look as QL
import pz_theme as T
from pz_i18n import LANGS, get_lang, lang_name, tr


def all_themes() -> dict:
    themes = T.load_themes()
    themes["qt_blue"] = dict(QL.SAMPLE)
    return themes


def pixmap(data: str) -> QPixmap:
    pix = QPixmap()
    pix.loadFromData(base64.b64decode(data))
    return pix


class Bridge(QObject):
    """Передаёт вызовы из рабочих потоков в поток окна."""
    call = Signal(object)

    def __init__(self):
        super().__init__()
        self.call.connect(lambda task: task(), Qt.QueuedConnection)


class Window(QWidget):
    def __init__(self, model=None):
        super().__init__()
        self.settings = T.load_settings()
        L.init_language(self.settings)
        self.model = model or L.Model(self.settings)
        self.settings = self.model.settings
        self.bridge = Bridge()
        self.busy = self.cancelled = self.refreshing = False
        self.switch = None                  # что открыть после закрытия: "qt" (смена языка) или "classic"
        self.phase = 0.0
        self.anim = None
        self.picture = QPixmap(str(self.settings.get("qt_picture", "")))
        self.themes = all_themes()
        self.theme = self.themes["qt_blue"]
        self.dark_system = T.system_prefers_dark()
        self.anim_timer = QTimer(self)
        self.anim_timer.setSingleShot(True)
        self.anim_timer.timeout.connect(self.anim_step)

        self.setWindowTitle(f"Portabilizer Launcher {L.VERSION}")
        self.setWindowIcon(QIcon(pixmap(pz_icons.ICONS["smooth64"])))
        self.resize(1180, 680)
        self.setMinimumSize(1000, 560)
        outer = QHBoxLayout(self)
        outer.setContentsMargins(16, 16, 16, 16)
        outer.addWidget(self.left_panel())
        tabs = self.tabs = QTabWidget()
        self.news = QPlainTextEdit()
        self.news.setReadOnly(True)
        self.tab_set = self.settings_tab()
        self.tab_vers = self.manager_tab()
        self.log_box = QPlainTextEdit()
        self.log_box.setReadOnly(True)
        self.tab_about = self.about_tab()
        self.tab_lang = self.lang_tab()
        for page, title in ((self.news, "Что нового"), (self.tab_set, "Лаунчер"),
                            (self.tab_vers, "Менеджер версий"), (self.look_tab(), "Оформление"),
                            (self.log_box, "Журнал"), (self.tab_about, "О программе"), (self.tab_lang, "Язык")):
            tabs.addTab(page, tr(title))
        tabs.setTabIcon(tabs.indexOf(self.tab_lang), QIcon(pixmap(pz_icons.GLOBE["smooth"])))
        outer.addWidget(tabs, 1)

        self.restyle()
        self.model.scan_installed()          # установленные видны сразу, не дожидаясь GitHub
        self.fill_list()
        for ms, slot in ((33, self.animate), (1500, self.follow_system)):
            timer = QTimer(self)
            timer.timeout.connect(slot)
            timer.start(ms)
        saved = self.settings.get("qt_anim", "")
        if saved and Path(saved).is_file():
            QTimer.singleShot(200, lambda: self.load_animation(saved, remember=False))

    def start_background(self):
        """Проверка версий и вопрос о ярлыке (не вызывается в тестах)."""
        QTimer.singleShot(200, lambda: self.refresh(startup=True))
        QTimer.singleShot(1500, self.first_run_shortcut)

    # ------------------------------------------------------------ общее
    def save(self):
        T.save_settings(self.settings)

    def remember(self, key, value):
        self.settings[key] = value
        self.save()

    def log(self, msg):
        line = f"[{time.strftime('%H:%M:%S')}] {msg}"
        self.bridge.call.emit(lambda: self.log_box.appendPlainText(line))

    def background(self, fn, done):
        """fn в потоке, (результат, ошибка) отдаются done в потоке окна."""
        def work():
            try:
                res, err = fn(), None
            except Exception as e:                          # noqa: BLE001
                res, err = None, e
            self.bridge.call.emit(lambda: done(res, err))
        threading.Thread(target=work, daemon=True).start()

    def box(self, title, text, buttons):
        box = QMessageBox(self)
        box.setWindowTitle(title)
        box.setTextFormat(Qt.PlainText)
        box.setText(text)
        made = [box.addButton(label, QMessageBox.ActionRole) for label in buttons]
        box.setEscapeButton(made[-1])
        box.exec()
        return made.index(box.clickedButton())

    def ask(self, title, text) -> bool:
        return self.box(title, text, [tr("Да"), tr("Нет")]) == 0

    def info(self, title, text):
        self.box(title, text, [tr("Закрыть")])

    def button(self, text, slot):
        b = QPushButton(text)
        b.clicked.connect(lambda _=False: slot())
        return b

    def label(self, text, wrap=True):
        lab = QLabel(text)
        lab.setWordWrap(wrap)
        return lab

    # ------------------------------------------------------------ левая панель
    def left_panel(self):
        left = QFrame()
        left.setObjectName("left")
        left.setFixedWidth(310)
        v = QVBoxLayout(left)
        v.addWidget(QLabel(tr("Версии Portabilizer")))
        self.tv = QTreeWidget()
        self.tv.setHeaderLabels([tr("Версия"), tr("Состояние")])
        self.tv.setRootIsDecorated(False)
        self.tv.setColumnWidth(0, 100)
        self.tv.itemSelectionChanged.connect(self.update_buttons)
        self.tv.itemDoubleClicked.connect(lambda *_: self.do_main())
        v.addWidget(self.tv, 1)
        self.normal, self.radical = QRadioButton(tr("Обычный режим")), QRadioButton(tr("Режим R (радикальный)"))
        group = QButtonGroup(left)
        for r in (self.normal, self.radical):
            group.addButton(r)
            v.addWidget(r)
        (self.radical if self.settings.get("mode") == "r" else self.normal).setChecked(True)
        self.radical.toggled.connect(self.mode_changed)
        self.r_hint = self.label(tr("R: после успешной сборки исходный файл удаляется. Программа "
                                    "попросит подтверждение."))
        self.banner = self.label("")
        v.addWidget(self.r_hint)
        v.addWidget(self.banner)
        self.banner.hide()
        self.pb = QProgressBar()
        self.btn_cancel = self.button(tr("Отмена"), self.cancel)
        v.addWidget(self.pb)
        v.addWidget(self.btn_cancel)
        self.pb.hide()
        self.btn_cancel.hide()
        self.btn_main = self.button(tr("Запустить"), self.do_main)
        v.addWidget(self.btn_main)
        grid = QGridLayout()                # по две кнопки в ряд: длинные подписи на других языках помещаются
        self.btn_info = self.button(tr("Инфо"), self.do_info)
        self.btn_menu = self.button("≡", self.show_menu)
        for i, b in enumerate((self.btn_info, self.button(tr("Папка"), self.do_dir),
                               self.button(tr("Обновить"), self.refresh), self.btn_menu)):
            grid.addWidget(b, i // 2, i % 2)
        v.addLayout(grid)
        self.status = self.label(tr("Загружаю список версий..."))
        v.addWidget(self.status)
        return left

    # ------------------------------------------------------------ вкладки
    def settings_tab(self):
        tab = QWidget()
        g = QGridLayout(tab)
        g.addWidget(QLabel(tr("Папка версий:")), 0, 0)
        self.dir_edit = QLineEdit(str(self.model.versions_dir))
        self.dir_edit.editingFinished.connect(self.settings_changed)
        g.addWidget(self.dir_edit, 0, 1)
        g.addWidget(self.button("...", self.pick_dir), 0, 2)
        self.checks = {}
        for row, (key, default, text) in enumerate((
                ("show_beta", True, "Показывать пробные версии (Beta)"),
                ("close_after_launch", False, "Закрывать лаунчер после запуска версии"),
                ("offer_version_shortcut", True, "Предлагать ярлык на рабочем столе после установки версии")), 1):
            box = QCheckBox(tr(text))
            box.setChecked(bool(self.settings.get(key, default)))
            box.toggled.connect(lambda _on: self.settings_changed())
            self.checks[key] = box
            g.addWidget(box, row, 0, 1, 3)
        g.addWidget(self.label(tr("Источник версий: {url}. Новые версии появляются в списке после «Обновить». "
                                  "Версии, добавленные вручную, остаются в папке версий и в списке.",
                                  url=L.REPO_URL)), 4, 0, 1, 3)
        g.setRowStretch(5, 1)
        return tab

    def manager_tab(self):
        tab = QWidget()
        v = QVBoxLayout(tab)
        self.mv = QTreeWidget()
        self.mv.setHeaderLabels([tr("Версия"), tr("Размер"), tr("Папка")])
        self.mv.setRootIsDecorated(False)
        self.mv.header().setSectionResizeMode(2, QHeaderView.Stretch)
        v.addWidget(self.mv)
        row = QHBoxLayout()
        row.addWidget(self.button(tr("Открыть папку"), lambda: self.open_folder(self.model.folder_of(self.managed()))))
        row.addWidget(self.button(tr("Удалить версию"), lambda: self.do_remove(self.managed())))
        row.addWidget(self.button(tr("Добавить свою версию (zip или exe)..."), self.do_add_file))
        row.addStretch()
        v.addLayout(row)
        return tab

    def about_tab(self):
        tab = QWidget()
        v = QVBoxLayout(tab)
        v.addWidget(self.label(
            f"Portabilizer Launcher {L.VERSION}\n\n"
            + tr("Устанавливает и запускает версии Portabilizer: обычный режим и режим R в одной версии. "
                 "Каждая версия лежит в своей папке и не мешает другим. Контрольная сумма скачанного "
                 "файла проверяется перед установкой.")
            + "\n\n" + tr("Репозиторий: {url}", url=L.REPO_URL)))
        row = QHBoxLayout()
        row.addWidget(self.button(tr("Открыть репозиторий"), lambda: webbrowser.open(L.REPO_URL)))
        row.addStretch()
        v.addLayout(row)
        v.addStretch()
        return tab

    def lang_tab(self):
        tab = QWidget()
        v = QVBoxLayout(tab)
        v.addWidget(QLabel(tr("Язык интерфейса:")))
        v.addWidget(self.label(tr("Язык меняется сразу: окно перезапустится само, версии и настройки сохранятся.")))
        self.lang_list = QListWidget()
        now = get_lang()
        for code, native in LANGS:
            here = lang_name(now, code)
            item = QListWidgetItem(("✓ " if code == now else "") + native + ("" if here == native else f"\n{here}"))
            item.setData(Qt.UserRole, code)
            self.lang_list.addItem(item)
        self.lang_list.itemClicked.connect(lambda item: self.change_language(item.data(Qt.UserRole)))
        v.addWidget(self.lang_list)
        return tab

    def change_language(self, code):
        if code == get_lang():
            return
        if self.busy and not self.ask(tr("Идёт установка"), tr("Прервать установку и выйти?")):
            return
        self.remember("language", code)
        self.leave("qt")

    def leave(self, target):
        self.switch = target
        self.cancelled = True
        self.busy = False
        self.close()

    # ------------------------------------------------------------ оформление
    def look_tab(self):
        tab = QWidget()
        g = QGridLayout(tab)
        g.addWidget(self.label(tr("Внешний вид окна. Изменения применяются сразу. Режим R включает красную тему.")),
                    0, 0, 1, 3)
        self.theme_boxes = []
        rows = ((tr("Тема:"), "appearance", self.appearance_choices),
                (tr("Тёмная красная (R):"), "dark_r", lambda: self.red_choices("dark")),
                (tr("Светлая красная (R):"), "light_r", lambda: self.red_choices("light")))
        for r, (text, key, getter) in enumerate(rows, 1):
            combo = QComboBox()
            g.addWidget(QLabel(text), r, 0)
            g.addWidget(combo, r, 1, 1, 2)
            combo.activated.connect(lambda _i, k=key, b=combo, get=getter: self.theme_chosen(k, b, get))
            self.theme_boxes.append((combo, key, getter))
        self.swatches = QHBoxLayout()
        g.addLayout(self.swatches, 4, 0, 1, 3)
        self.swatch_note = self.label("")
        g.addWidget(self.swatch_note, 5, 0, 1, 3)
        row = QHBoxLayout()
        for text, slot in (("Выбрать свой цвет...", self.pick_color), ("Открыть папку themes", self.open_themes),
                           ("Обновить список тем", self.reload_themes)):
            row.addWidget(self.button(tr(text), slot))
        row.addStretch()
        g.addLayout(row, 6, 0, 1, 3)
        for r, (text, key, allowed, default) in enumerate((("Размер интерфейса:", "ui_scale", QL.SCALES, 100),
                                                          ("Прозрачность окна:", "ui_alpha", QL.ALPHAS, 0)), 7):
            combo = QComboBox()
            combo.addItems([f"{x} %" for x in allowed])
            combo.setCurrentText(f"{QL.setting(self.settings, key, allowed, default)} %")
            combo.activated.connect(lambda _i, k=key, b=combo: (
                self.remember(k, int(b.currentText().split()[0])), self.restyle()))
            g.addWidget(QLabel(tr(text)), r, 0)
            g.addWidget(combo, r, 1)
        g.addWidget(QLabel(tr("Прозрачность кнопок, вкладок и панелей:")), 9, 0, 1, 3)
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, 90)
        self.slider.setValue(int(self.settings.get("qt_alpha", 45)))
        self.slider.valueChanged.connect(lambda x: (self.remember("qt_alpha", x), self.restyle()))
        g.addWidget(self.slider, 10, 0, 1, 3)
        row = QHBoxLayout()
        for text, slot in (("Выбрать картинку...", self.pick_picture),
                           ("Добавить анимированную картинку...", self.pick_animation),
                           ("Убрать картинку", self.drop_picture)):
            row.addWidget(self.button(tr(text), slot))
        row.addStretch()
        g.addLayout(row, 11, 0, 1, 3)
        self.loop_blend = QCheckBox(tr("Анимация без шва: конец плавно переходит в начало"))
        self.loop_blend.setChecked(bool(self.settings.get("qt_anim_blend", True)))
        self.loop_blend.toggled.connect(self.loop_blend_changed)
        self.moving = QCheckBox(tr("Движущийся фон (когда нет картинки)"))
        self.moving.setChecked(bool(self.settings.get("qt_animate", True)))
        self.moving.toggled.connect(lambda on: self.remember("qt_animate", on))
        g.addWidget(self.moving, 12, 0, 1, 3)
        g.addWidget(QLabel(tr("Вид движущегося фона:")), 13, 0)
        self.bg_style = QComboBox()
        for name, value in (("Волны", "waves"), ("Цветные пятна", "blobs")):
            self.bg_style.addItem(tr(name), value)
        self.bg_style.setCurrentIndex(1 if self.settings.get("qt_bg_style") == "blobs" else 0)
        self.bg_style.activated.connect(lambda _i: (self.remember("qt_bg_style", self.bg_style.currentData()),
                                                    self.update()))
        g.addWidget(self.bg_style, 13, 1)
        g.addWidget(self.loop_blend, 14, 0, 1, 3)
        g.addWidget(self.button(tr("Старая версия"), lambda: self.leave("classic")), 15, 0)
        g.setRowStretch(16, 1)
        g.setColumnStretch(1, 1)
        self.fill_theme_boxes()
        return tab

    def appearance_choices(self):
        d = {tr(v): k for k, v in T.APPEARANCES.items() if k != "classic"}
        d[tr(QL.SAMPLE["name"])] = "qt_blue"
        for tid, t in self.themes.items():
            if not t.get("r") and t.get("user"):
                d[tr(t["name"]) + tr(" (своя)")] = tid
        return d

    def red_choices(self, kind):
        return {tr(t["name"]) + (tr(" (своя)") if t.get("user") else ""): tid
                for tid, t in self.themes.items() if t.get("r") and t["kind"] == kind}

    def fill_theme_boxes(self):
        defaults = {"appearance": "qt_blue", "dark_r": "dark_r_charcoal", "light_r": "light_r"}
        for combo, key, getter in self.theme_boxes:
            choices = getter()
            combo.clear()
            combo.addItems(list(choices))
            now = self.settings.get(key, defaults[key])
            combo.setCurrentText(next((n for n, k in choices.items() if k == now), next(iter(choices), "")))

    def theme_chosen(self, key, combo, getter):
        self.remember(key, getter().get(combo.currentText(), self.settings.get(key)))
        self.restyle()

    def reload_themes(self):
        self.themes = all_themes()
        self.fill_theme_boxes()
        self.restyle()

    def open_themes(self):
        self.open_folder(C.data_dir() / "themes")

    def current_theme(self):
        s = dict(self.settings)
        s.setdefault("appearance", "qt_blue")
        radical = self.radical.isChecked()
        return T.pick_theme(s, radical, self.themes, self.dark_system) or \
            self.themes["dark" if self.dark_system else "light"]

    def restyle(self):
        t = self.theme = self.current_theme()
        k = 1 - int(self.settings.get("qt_alpha", 45)) / 100
        scale = QL.setting(self.settings, "ui_scale", QL.SCALES, 100)
        self.setStyleSheet(QL.style_sheet(t, int(210 * k), int(90 * k), int(230 * k), int(170 * k), scale)
                           + f"\nQFrame#left {{ background: {QL.rgba(t['surface'], int(210 * k))}; border-radius: 8px; }}")
        self.setWindowOpacity(1 - QL.setting(self.settings, "ui_alpha", QL.ALPHAS, 0) / 100)
        self.r_hint.setVisible(self.radical.isChecked())
        self.r_hint.setStyleSheet(f"color: {t['danger']};")
        if hasattr(self, "swatches"):
            while self.swatches.count():
                item = self.swatches.takeAt(0)
                if item.widget():
                    item.widget().deleteLater()
            for role in QL.SHADES:
                sw = QFrame()
                sw.setFixedSize(34, 22)
                sw.setStyleSheet(f"background: {t[role]}; border: 1px solid {t['border']};")
                self.swatches.addWidget(sw)
            self.swatches.addStretch()
            self.swatch_note.setText(tr("Сейчас: {name}", name=tr(t["name"])))
        if os.name == "nt":                                 # тёмная рамка окна в Windows 10/11
            try:
                import ctypes
                val = ctypes.c_int(1 if t["kind"] == "dark" else 0)
                ctypes.windll.dwmapi.DwmSetWindowAttribute(int(self.winId()), 20, ctypes.byref(val), 4)
            except Exception:                               # noqa: BLE001
                pass
        self.update()

    def follow_system(self):
        dark = T.system_prefers_dark()
        if dark != self.dark_system:
            self.dark_system = dark
            self.restyle()

    def use_color(self, accent, tint):
        try:
            t = T.make_theme_from_color(accent, self.theme["kind"], bg_tint=tint, name="Мой цвет")
            d = C.data_dir() / "themes"
            d.mkdir(exist_ok=True)
            (d / "my_color.json").write_text(json.dumps(t, ensure_ascii=False, indent=2), encoding="utf-8")
        except (ValueError, OSError) as e:
            self.info(tr("Свой цвет"), str(e))
            return
        self.remember("appearance", "my_color")
        self.reload_themes()

    def pick_color(self):
        col = QColorDialog.getColor(QColor(self.theme["accent"]), self, tr("Главный цвет"))
        if col.isValid():
            tint = self.ask(tr("Свой цвет"), tr("Подкрасить в этот цвет и фон окна?\n\nНет - фон останется нейтральным."))
            self.use_color(col.name(), col.name() if tint else None)

    def adopt_colors(self, image: QImage):
        small = image.scaled(64, 64, Qt.IgnoreAspectRatio, Qt.SmoothTransformation).convertToFormat(QImage.Format_RGB32)
        main, accent = QL.palette(QL.image_sample(small))
        self.use_color(accent, main)

    def pick_picture(self):
        path, _ = QFileDialog.getOpenFileName(self, tr("Картинка"), "", tr("Картинки") + " (*.png *.jpg *.jpeg *.bmp)")
        if not path:
            return
        pix = QPixmap(path)
        if pix.isNull():
            self.info("Portabilizer", tr("Не удалось использовать картинку: {e}", e=tr("картинка не читается")))
            return
        self.picture, self.anim = pix, None
        self.anim_timer.stop()
        self.settings["qt_anim"] = ""
        self.remember("qt_picture", path)
        self.adopt_colors(pix.toImage())

    def pick_animation(self):
        path, _ = QFileDialog.getOpenFileName(self, tr("Анимированная картинка"), "",
                                              tr("Анимация") + " (*.gif *.webp *.apng)")
        if path:
            self.load_animation(path)

    def load_animation(self, path, remember=True) -> bool:
        QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            data = QA.load(path, self.loop_blend.isChecked())
        finally:
            QApplication.restoreOverrideCursor()
        if not data:
            if remember:
                self.info("Portabilizer", tr("Не удалось использовать картинку: {e}",
                                             e=tr("это не анимация или файл не читается")))
            return False
        self.anim, self.picture = QA.Player(*data), QPixmap()
        if remember:
            self.settings["qt_picture"] = ""
            self.remember("qt_anim", path)
            self.adopt_colors(self.anim.frame())
        self.anim_timer.start(self.anim.delay())
        self.update()
        return True

    def loop_blend_changed(self, on):
        self.remember("qt_anim_blend", on)
        path = self.settings.get("qt_anim", "")
        if self.anim and path:
            self.load_animation(path, remember=False)

    def drop_picture(self):
        self.picture, self.anim = QPixmap(), None
        self.anim_timer.stop()
        self.settings["qt_picture"] = ""
        self.remember("qt_anim", "")
        self.update()

    def anim_step(self):
        if not self.anim:
            return
        self.anim.advance()
        if not self.isMinimized():
            self.update()
        self.anim_timer.start(self.anim.delay())

    def animate(self):
        if self.picture.isNull() and not self.anim and self.moving.isChecked() and not self.isMinimized():
            self.phase += 0.015
            self.update()

    def paintEvent(self, _event):
        p = QPainter(self)
        w, h = self.width(), self.height()
        if self.anim:
            img = self.anim.frame().scaled(w, h, Qt.KeepAspectRatioByExpanding, Qt.FastTransformation)
            p.drawImage((w - img.width()) // 2, (h - img.height()) // 2, img)
            return
        if not self.picture.isNull():
            img = self.picture.scaled(w, h, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            p.drawPixmap((w - img.width()) // 2, (h - img.height()) // 2, img)
            return
        p.fillRect(self.rect(), QColor(self.theme["bg"]))
        light = self.theme["kind"] == "light"
        if self.bg_style.currentData() == "waves":
            QA.paint_waves(p, w, h, self.phase, QL.blobs(self.theme), light)
            return
        for i, color in enumerate(QL.blobs(self.theme)):
            a = self.phase * (1 + i * 0.35) + i * 2.1
            center = QPointF(w * (0.5 + 0.4 * math.cos(a)), h * (0.5 + 0.4 * math.sin(a * 1.3)))
            grad = QRadialGradient(center, max(w, h) * 0.55)
            grad.setColorAt(0, QColor(color).darker(150) if light else QColor(color))
            grad.setColorAt(1, QColor(0, 0, 0, 0))
            p.fillRect(self.rect(), grad)

    # ------------------------------------------------------------ список и действия
    def selected_tag(self):
        items = self.tv.selectedItems()
        return items[0].data(0, Qt.UserRole) if items else ""

    def managed(self):
        items = self.mv.selectedItems()
        return items[0].text(0) if items else ""

    def fill_list(self, keep=None):
        keep = keep or self.selected_tag() or self.settings.get("last_tag", "")
        self.tv.blockSignals(True)
        self.tv.clear()
        colors = {"inst": "ok", "avail": "fg", "new": "warn", "local": "muted"}
        chosen = None
        for r in self.model.rows():
            item = QTreeWidgetItem([r["title"], r["state"]])
            item.setData(0, Qt.UserRole, r["tag"])
            item.setToolTip(1, r["state"])
            for col in (0, 1):
                item.setForeground(col, QColor(self.theme[colors[r["kind"]]]))
            self.tv.addTopLevelItem(item)
            if r["tag"] == keep:
                chosen = item
        chosen = chosen or self.tv.topLevelItem(0)
        if chosen:
            self.tv.setCurrentItem(chosen)
        self.tv.blockSignals(False)
        self.mv.clear()
        for tag, d in self.model.installed.items():
            self.mv.addTopLevelItem(QTreeWidgetItem([tag, C.fmt_size(self.model.disk_size(tag)), str(d)]))
        self.update_buttons()

    def update_buttons(self):
        if self.busy:
            return
        tag = self.selected_tag()
        kind, text = self.model.action(tag) if tag else ("none", tr("Запустить"))
        self.btn_main.setText(text)
        self.btn_main.setEnabled(kind != "none")
        self.btn_info.setEnabled(bool(tag))
        self.news.setPlainText(self.model.info(tag) if tag else tr("Выберите версию в списке слева."))
        if tag:
            self.settings["last_tag"] = tag

    def mode_changed(self, _on):
        self.remember("mode", "r" if self.radical.isChecked() else "normal")
        self.restyle()
        self.fill_list()

    def refresh(self, startup=False):
        if self.busy or self.refreshing:
            return
        self.refreshing = True
        self.status.setText(tr("Проверяю версии в GitHub..."))

        def done(res, err):
            self.refreshing = False
            self.status.setText(res if res else tr("Ошибка: {e}", e=err))
            self.log(res or str(err))
            self.fill_list()
            self.check_new(startup)
        self.background(self.model.refresh, done)

    def check_new(self, startup=False):
        ln = self.model.launcher_new
        if ln and startup and self.settings.get("notified_launcher") != ln["tag"]:
            self.remember("notified_launcher", ln["tag"])
            if self.ask(tr("Новая версия лаунчера"),
                        tr("Вышел новый Portabilizer Launcher {v} (у вас {cur}).\n\nОткрыть страницу загрузки?",
                           v=ln["version"], cur=L.VERSION)):
                webbrowser.open(ln["url"] or L.REPO_URL + "/releases")
        r = self.model.new_version()
        if r is None:
            if ln:
                self.banner.setText(tr("Вышел новый лаунчер {v}: {url}", v=ln["version"],
                                       url=f"{L.REPO_URL}/releases"))
            self.banner.setVisible(bool(ln))
            return
        self.banner.setText(tr("Доступна новая версия: {tag}. Выберите её и нажмите «Установить».", tag=r.tag)
                            + (tr("\nИ новый лаунчер {v}.", v=ln["version"]) if ln else ""))
        self.banner.show()
        if startup and self.settings.get("notified_tag") != r.tag:
            self.remember("notified_tag", r.tag)
            first = (self.model.notes_for(r) or "").strip().splitlines()[:6]
            if self.ask(tr("Новая версия Portabilizer"),
                        tr("Вышла новая версия: {tag}.\n\n{notes}\n\nУстановить сейчас?",
                           tag=r.tag, notes="\n".join(first))):
                self.fill_list(r.tag)
                self.do_install(r.tag)

    def set_busy(self, on):
        self.busy = on
        self.pb.setVisible(on)
        self.btn_cancel.setVisible(on)
        self.tv.setEnabled(not on)
        self.btn_main.setEnabled(not on)
        self.pb.setRange(0, 100)
        self.pb.setValue(0)

    def cancel(self):
        self.cancelled = True

    def progress(self, got, total):
        if total:
            self.pb.setRange(0, 100)
            self.pb.setValue(int(got * 100 / total))
            self.status.setText(tr("Скачано {got} из {total}", got=C.fmt_size(got), total=C.fmt_size(total)))
        else:
            self.pb.setRange(0, 0)

    def do_install(self, tag):
        self.cancelled = False
        self.set_busy(True)
        self.status.setText(tr("Устанавливаю {tag}...", tag=tag))

        def progress(got, total):
            self.bridge.call.emit(lambda: self.progress(got, total))

        def finished(_res, err):
            self.set_busy(False)
            if err is None:
                self.status.setText(tr("Версия {tag} установлена.", tag=tag))
                self.fill_list(tag)
                self.check_new()
                self.offer_version_shortcut(tag)
            elif isinstance(err, C.Cancelled):
                self.status.setText(tr("Установка отменена."))
                self.update_buttons()
            else:
                self.status.setText(tr("Не удалось установить версию."))
                self.log(tr("Ошибка установки {tag}: {err}", tag=tag, err=err))
                self.info(tr("Установка"), tr("Не удалось установить {tag}:\n\n{err}", tag=tag, err=err))
                self.update_buttons()
        self.background(lambda: self.model.install(tag, progress, lambda: self.cancelled, self.log), finished)

    def do_main(self):
        tag = self.selected_tag()
        if not tag or self.busy:
            return
        kind, _text = self.model.action(tag)
        if kind == "install":
            self.do_install(tag)
        elif kind == "launch":
            radical = self.radical.isChecked()
            try:
                self.model.launch(tag, radical)
            except (OSError, ValueError) as e:
                self.info(tr("Запуск"), tr("Не удалось запустить {tag}:\n\n{e}", tag=tag, e=e))
                return
            self.log(tr("Запущена версия {tag}", tag=tag) + (tr(" (режим R)") if radical else "") + ".")
            self.status.setText(tr("Запущено: {tag}", tag=tag) + (" (R)" if radical else ""))
            if self.settings.get("close_after_launch"):
                QTimer.singleShot(600, self.close)

    def open_folder(self, path):
        try:
            Path(path).mkdir(parents=True, exist_ok=True)
            if os.name == "nt":
                os.startfile(str(path))      # noqa
            else:
                webbrowser.open(Path(path).as_uri())
        except OSError as e:
            self.info(tr("Папка"), tr("Не удалось открыть: {e}", e=e))

    def do_dir(self):
        tag = self.selected_tag()
        self.open_folder(self.model.folder_of(tag) if tag in self.model.installed else self.model.versions_dir)

    def do_info(self):
        tag = self.selected_tag()
        if tag:
            self.info(tr("Версия {tag}", tag=tag), self.model.info(tag))

    def do_remove(self, tag=None):
        tag = tag or self.selected_tag()
        if tag not in self.model.installed:
            return
        if not self.ask(tr("Удалить версию"), tr("Удалить версию {tag} с диска?\n\n{path}",
                                                 tag=tag, path=self.model.installed[tag])):
            return
        try:
            self.model.remove(tag)
            self.log(tr("Удалена версия {tag}.", tag=tag))
        except (OSError, ValueError) as e:
            self.info(tr("Удаление"), str(e))
        self.fill_list()

    def do_add_file(self):
        p, _ = QFileDialog.getOpenFileName(self, tr("Добавить версию"), "",
                                           tr("Версия Portabilizer") + " (*.zip *.exe);;" + tr("Все файлы") + " (*)")
        if not p:
            return
        name, ok = QInputDialog.getText(self, tr("Название версии"), tr("Как назвать версию (например, v7.3)?"),
                                        text=Path(p).stem)
        if not ok or not name:
            return
        try:
            self.model.import_file(p, name)
            self.log(tr("Добавлена версия {name} из {p}.", name=name, p=p))
        except (OSError, ValueError) as e:
            self.info(tr("Добавить версию"), str(e))
            return
        self.fill_list(name.strip())

    def show_menu(self):
        menu = QMenu(self)
        go = self.tabs.setCurrentWidget
        for text, slot in (("Настройки лаунчера", lambda: go(self.tab_set)),
                           ("Менеджер версий", lambda: go(self.tab_vers)),
                           ("Язык", lambda: go(self.tab_lang)),
                           ("Добавить свою версию...", self.do_add_file),
                           ("Удалить выбранную версию", self.do_remove), (None, None),
                           ("Создать ярлык на рабочем столе", self.make_shortcut),
                           ("Создать ярлык выбранной версии на рабочем столе",
                            lambda: self.make_version_shortcut(self.selected_tag())),
                           ("Открыть папку версий", lambda: self.open_folder(self.model.versions_dir)),
                           ("О программе", lambda: go(self.tab_about))):
            if text is None:
                menu.addSeparator()
            else:
                menu.addAction(tr(text)).triggered.connect(lambda _=False, f=slot: f())
        menu.exec(self.btn_menu.mapToGlobal(self.btn_menu.rect().bottomLeft()))

    def make_shortcut(self):
        if not getattr(sys, "frozen", False):
            self.info(tr("Ярлык"), tr("Ярлык создаётся для собранного Portabilizer Launcher.exe "
                                      "(build_launcher.bat). Из исходников он не нужен."))
            return
        try:
            path = C.create_desktop_shortcut(sys.executable, "Portabilizer Launcher")
            self.log(tr("Создан ярлык: {p}", p=path))
            self.info(tr("Ярлык"), tr("Ярлык создан:\n{p}", p=path))
        except OSError as e:
            self.log(tr("Ярлык не создан: {e}", e=e))
            self.info(tr("Ярлык"), tr("Не удалось создать ярлык: {e}", e=e))

    def first_run_shortcut(self):
        if getattr(sys, "frozen", False) and not self.settings.get("shortcut_asked"):
            self.remember("shortcut_asked", True)
            if self.ask(tr("Ярлык"), tr("Создать ярлык Portabilizer Launcher на рабочем столе?")):
                self.make_shortcut()

    def make_version_shortcut(self, tag):
        exe = self.model.exe_of(tag) if tag else None
        if not exe:
            return
        try:
            path = C.create_version_shortcut(exe, tag, self.radical.isChecked())
        except OSError as e:
            self.log(tr("Ярлык не создан: {e}", e=e))
            self.info(tr("Ярлык"), tr("Не удалось создать ярлык: {e}", e=e))
            return
        self.log(tr("Ярлык версии: {p}", p=path))
        self.info(tr("Ярлык"), tr("Ярлык создан:\n{p}", p=path))

    def offer_version_shortcut(self, tag):
        if os.name == "nt" and self.settings.get("offer_version_shortcut", True) and self.ask(
                tr("Ярлык"), tr("Версия {tag} установлена.\n\nСоздать ярлык этой версии Portabilizer на рабочем столе?",
                                tag=tag)):
            self.make_version_shortcut(tag)

    def pick_dir(self):
        d = QFileDialog.getExistingDirectory(self, tr("Папка версий:"), self.dir_edit.text())
        if d:
            self.dir_edit.setText(d)
            self.settings_changed()

    def settings_changed(self):
        for key, box in self.checks.items():
            self.settings[key] = box.isChecked()
        d = self.dir_edit.text().strip()
        self.settings["versions_dir"] = "" if d == str(C.data_dir() / "versions") else d
        self.save()
        self.model.scan_installed()
        self.fill_list()

    def closeEvent(self, event):
        if self.busy and not self.ask(tr("Идёт установка"), tr("Прервать установку и выйти?")):
            event.ignore()
            return
        self.cancelled = True
        self.save()
        event.accept()


def main():
    """Окно Qt. Возвращает "qt" (сменили язык), "classic" (просят старое окно) или None."""
    app = QApplication.instance() or QApplication(sys.argv)
    win = Window()
    if not os.environ.get(T.HOME_ENV) and T.is_temp_location(T.app_dir()):
        win.log(f"Лаунчер запущен из временной папки (например, прямо из архива). "
                f"Версии и настройки хранятся в {T.data_dir()}")
    win.start_background()
    win.show()
    app.exec()
    return win.switch
