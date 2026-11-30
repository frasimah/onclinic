"""Общее для группы «info» (Кредит и рассрочка, Пациентам, Лицензии, 404, Вопрос-ответ). Файл с «_» сборщик пропускает."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build as B  # noqa: E402,F401
import layout as S  # noqa: E402,F401
from routes import R, by_label  # noqa: E402,F401

ROOT = Path(__file__).resolve().parent.parent.parent
CSS = ["css/info.css"]
JS = ["js/info.js"]
e = B.e


def shead(title, pt=100, pb=50):
    """Заголовок раздела внутри страницы (40/46 → 30/34). pt/pb — отступы сверху/снизу на 1920, на 390 — 40/24."""
    return f'<div class="info-shead wrap" style="--pt:{pt};--pb:{pb}"><h2 class="info-h2" data-reveal>{e(title)}</h2></div>'


def write(build):
    name, html = build()
    (ROOT / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
