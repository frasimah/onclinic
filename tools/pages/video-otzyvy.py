#!/usr/bin/env python3
"""Страница «Видеоотзывы» (макеты «Видеоотзывы» 1920 / «Видеоотзывы — 390 (mobile)»). Собрать: python3 tools/pages/video-otzyvy.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _reviews as RV  # noqa: E402 — разметка группы и окно «Оставить отзыв»

SLUG = "video-otzyvy"


def build():
    return f"{SLUG}.html", RV.page(video=True)


if __name__ == "__main__":
    name, html = build()
    (Path(__file__).resolve().parent.parent.parent / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
