#!/usr/bin/env python3
"""Образец страницы. Скопировать в tools/pages/<slug>.py, заполнить content. Собрать: python3 tools/pages/<slug>.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build as B  # noqa: E402 — общие блоки Главной: B.doctors(), B.reviews(), B.cta(), B.addresses(), B.licenses()…
import layout as S  # noqa: E402 — S.page(), S.phead(), S.crumbs()
from routes import R  # noqa: E402 — адреса страниц

SLUG = "template"


def build():
    content = "\n".join([
        S.phead("Заголовок", [("раздел", R["uslugi"]), ("страница", None)], lead="Вводный абзац из макета"),
        B.cta(),
    ])
    return f"{SLUG}.html", S.page("Заголовок — ОН КЛИНИК", content, css=[f"css/{SLUG}.css"])


if __name__ == "__main__":
    name, html = build()
    (Path(__file__).resolve().parent.parent.parent / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
