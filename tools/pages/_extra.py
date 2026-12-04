"""Общий помощник для новых разделов группы «extra» (Вакансии, Уход, Проблемы, Beauty Блог, Новость).
Файл с «_» сборщик build_all.py пропускает."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build as B  # noqa: E402,F401
import layout as S  # noqa: E402,F401
from routes import R  # noqa: E402,F401

ROOT = Path(__file__).resolve().parent.parent.parent
CSS = ["css/extra.css"]
JS = ["js/extra.js"]
e = B.e


def save(build_fn):
    name, html = build_fn()
    (ROOT / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
