"""Окно лаунчера на Qt: вкладки, список, свой цвет без лишнего оттенка, размер, все языки. Без PySide6 пропускается."""
import os, sys, tempfile
from pathlib import Path
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
home = tempfile.mkdtemp()
os.environ["PORTABILIZER_LAUNCHER_HOME"] = home
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
try:
    from PySide6.QtGui import QImage, QColor
    from PySide6.QtWidgets import QApplication
except ImportError:
    print("PySide6 нет: пропущено"); sys.exit(0)
import colorsys
import launcher as L
import launcher_qt as Q
import pz_theme as T
from pz_i18n import CODES, tr

n = [0]
def check(c, msg):
    if not c:
        print("ПРОВАЛ:", msg); sys.exit(1)
    n[0] += 1

app = QApplication.instance() or QApplication([])
(Path(home) / "versions" / "v9.0").mkdir(parents=True)
(Path(home) / "versions" / "v9.0" / "Portabilizer.exe").write_bytes(b"MZ")
w = Q.Window()
w.show(); app.processEvents()
check(w.tabs.count() == 7, "семь вкладок лаунчера")
check([w.tabs.tabText(i) for i in range(7)] == ["Что нового", "Лаунчер", "Менеджер версий", "Оформление", "Журнал",
                                                 "О программе", "Язык"], "названия вкладок")
check(w.selected_tag() == "v9.0" and w.btn_main.text() == "Запустить", "установленная версия выбрана")
w.radical.setChecked(True); app.processEvents()
check(w.theme["r"] and w.r_hint.isVisible(), "режим R: красная тема и подсказка")
w.normal.setChecked(True)
for kind in ("light", "dark"):                       # «фон нейтральный»: серый без красноты
    t = T.make_theme_from_color("#2288cc", kind, bg_tint=None)
    r, g, b = (int(t["bg"][i:i + 2], 16) for i in (1, 3, 5))
    check(r == g == b, f"нейтральный фон {kind}: {t['bg']}")
w.use_color("#2288cc", None)
check(w.settings["appearance"] == "my_color" and w.theme["bg"] == T.make_theme_from_color("#2288cc", "dark")["bg"],
      "свой цвет применён")
w.remember("ui_scale", 150); w.restyle()
check("font-size: 21px" in w.styleSheet(), "размер интерфейса")
img = QImage(32, 32, QImage.Format_RGB32); img.fill(QColor("#336633"))
pic = str(Path(home) / "p.png"); img.save(pic)
w.picture.load(pic); w.adopt_colors(img); w.repaint(); app.processEvents()
for style in (0, 1):
    w.picture = Q.QPixmap(); w.bg_style.setCurrentIndex(style); w.repaint()
w.menu_ok = True
w.close()
for code in CODES:
    s = T.load_settings(); s["language"] = code; T.save_settings(s)
    w = Q.Window()
    check(w.tabs.tabText(1) == tr("Лаунчер"), f"язык {code}")
    w.deleteLater()
print(f"окно Qt: {n[0]} проверок пройдено")

# оттенки одного цвета остаются разными, подпись на кнопке читается
made = [T.make_theme_from_color(c, "dark") for c in ("#0044cc", "#3377ff", "#99bbff", "#ccddff", "#ffee00")]
check([t["accent"] for t in made] == ["#0044cc", "#3377ff", "#99bbff", "#ccddff", "#ffee00"], "кнопки ровно выбранного цвета")
check(all(T.contrast(t["accent_fg"], t["accent"]) >= 4.5 for t in made), "подпись на кнопке читается")
print(f"оттенки: {n[0]} проверок пройдено")
