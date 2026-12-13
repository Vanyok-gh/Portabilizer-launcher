"""Оформление окна на Qt (как в Portabilizer): стиль из палитры темы, синяя тема, цвета под картинку."""
import colorsys

import pz_theme as T

SCALES = (80, 90, 100, 110, 125, 150)       # размер интерфейса, %
ALPHAS = (0, 10, 20, 30, 40, 50)            # прозрачность окна, %


def setting(settings: dict, key: str, allowed, default):
    value = settings.get(key, default)
    return value if value in allowed else default


SHADES = ("bg", "surface", "surface2", "fg", "muted", "accent", "ok", "warn", "danger")


def rgba(hexcolor: str, alpha: int) -> str:
    h = hexcolor.lstrip("#")
    return "rgba(%d, %d, %d, %d)" % (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), max(0, min(255, alpha)))


def style_sheet(t: dict, panel: int, tab: int, button: int, field: int, scale: int = 100) -> str:
    """Таблица стилей Qt из палитры темы. Числа panel/tab/button/field: непрозрачность 0..255."""
    px = max(8, round(14 * scale / 100))
    # кнопки полупрозрачные: цвет подписи выбирается по тому, что получается на экране поверх фона темы
    on_button = T.text_on(T._mix(t['bg'], t['accent'], button / 255))
    return f"""
QWidget {{ color: {t['fg']}; font-size: {px}px; }}
QDialog, QMessageBox {{ background: {t['bg']}; }}
QLabel {{ background: transparent; }}
QTabWidget::pane {{ background: {rgba(t['surface'], panel)}; border: 1px solid {rgba(t['border'], 170)}; border-radius: 8px; }}
QTabBar::tab {{ background: {rgba(t['surface2'], tab)}; padding: 8px 11px; margin-right: 2px;
                border-top-left-radius: 8px; border-top-right-radius: 8px; }}
QTabBar::tab:selected {{ background: {rgba(t['accent'], button)}; color: {on_button}; }}
QPushButton {{ background: {rgba(t['accent'], button)}; color: {on_button};
               border: 1px solid {rgba(t['border'], 200)}; border-radius: 8px; padding: 8px 16px; }}
QPushButton:hover {{ background: {t['hover']}; color: {t['accent_fg']}; }}
QPushButton:disabled {{ color: {rgba(on_button, 110)}; }}
QLineEdit, QPlainTextEdit, QComboBox, QProgressBar, QTableWidget, QListWidget {{ background: {rgba(t['surface'], field)};
               border: 1px solid {rgba(t['border'], 200)}; border-radius: 6px; padding: 5px; }}
QComboBox QAbstractItemView {{ background: {t['surface']}; color: {t['fg']};
               selection-background-color: {t['sel_bg']}; selection-color: {t['sel_fg']}; }}
QListWidget::item {{ padding: 6px; }}
QListWidget::item:selected {{ background: {t['sel_bg']}; color: {t['sel_fg']}; }}
QTableWidget {{ gridline-color: {rgba(t['border'], 120)}; selection-background-color: {t['sel_bg']};
               selection-color: {t['sel_fg']}; }}
QHeaderView::section {{ background: {rgba(t['surface2'], tab)}; color: {t['fg']}; border: none; padding: 5px; }}
QProgressBar::chunk {{ background: {rgba(t['ok'], button)}; border-radius: 4px; }}
QCheckBox {{ background: transparent; }}
QTreeWidget, QTextEdit {{ background: {rgba(t['surface'], field)}; border: 1px solid {rgba(t['border'], 200)}; border-radius: 6px; }}
QTreeWidget::item {{ padding: 4px; }}
QTreeWidget::item:selected {{ background: {t['sel_bg']}; color: {t['sel_fg']}; }}
QMenu {{ background: {t['surface']}; border: 1px solid {t['border']}; }}
QMenu::item:selected {{ background: {t['sel_bg']}; color: {t['sel_fg']}; }}
QRadioButton, QScrollArea {{ background: transparent; }}
QHeaderView {{ background: transparent; border: none; }}
QRadioButton::indicator {{ width: 12px; height: 12px; border-radius: 7px; border: 1px solid {t['muted']}; background: {t['surface']}; }}
QRadioButton::indicator:checked {{ background: {t['accent']}; border: 1px solid {t['fg']}; }}
QTabBar QToolButton {{ background: {t['surface2']}; border: 1px solid {t['border']}; }}
QSlider::groove:horizontal {{ height: 4px; border-radius: 2px; background: {rgba(t['border'], 200)}; }}
QSlider::sub-page:horizontal {{ background: {t['accent']}; border-radius: 2px; }}
QSlider::handle:horizontal {{ width: 14px; margin: -6px 0; border-radius: 7px; background: {t['fg']}; }}
QToolTip {{ background: {t['surface']}; color: {t['fg']}; }}
QTabWidget QStackedWidget > QWidget {{ background: transparent; }}
"""


SAMPLE = {"id": "qt_blue", "name": "Синяя (образец Qt)", "kind": "dark", "r": False, "bg": "#0b1622",
          "surface": "#10202e", "surface2": "#1c3045", "fg": "#ffffff", "muted": "#9fb3c8", "border": "#4a6075",
          "accent": "#288cdc", "accent_fg": "#ffffff", "hover": "#46aafa", "sel_bg": "#288cdc", "sel_fg": "#ffffff",
          "ok": "#3cc882", "warn": "#ffc46b", "danger": "#ff8a8a", "dis": "#6f8396",
          "blobs": ("#1e90ff", "#9b4dff", "#00c896")}


def blobs(t: dict):
    """Цвета движущихся пятен фона из темы."""
    return t.get("blobs") or (t["accent"], t["hover"], t["ok"])


def sample(img, steps=48) -> list:
    """Цвета точек картинки tk.PhotoImage по сетке."""
    w, h = img.width(), img.height()
    out = []
    for i in range(steps):
        for j in range(steps):
            px = img.get(w * i // steps, h * j // steps)
            if isinstance(px, str):
                px = px.split()
            out.append(tuple(int(v) for v in px[:3]))
    return out


def palette(pixels) -> tuple:
    """(цвет фона, цвет кнопок): самый частый цвет и самый заметный из ярких."""
    buckets = {}
    for p in pixels:
        buckets.setdefault(tuple(v >> 5 for v in p), []).append(p)
    mean = {k: tuple(sum(c) // len(v) for c in zip(*v)) for k, v in buckets.items()}

    def vivid(k):
        _h, light, sat = colorsys.rgb_to_hls(*(v / 255 for v in mean[k]))
        return len(buckets[k]) ** 0.5 * sat if sat > 0.25 and 0.15 < light < 0.85 else 0
    main = max(buckets, key=lambda k: len(buckets[k]))
    accent = max(buckets, key=vivid)
    if not vivid(accent):
        accent = main
    return "#%02x%02x%02x" % mean[main], "#%02x%02x%02x" % mean[accent]


def image_sample(img, step_to=64):
    """Цвета пикселей уменьшенной QImage в виде, который понимает pzp_look.sample."""
    class View:
        def __init__(self, im): self.im = im
        def width(self): return self.im.width()
        def height(self): return self.im.height()
        def get(self, x, y):
            c = self.im.pixelColor(x, y)
            return (c.red(), c.green(), c.blue())
    return sample(View(img))
