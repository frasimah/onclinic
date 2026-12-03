#!/usr/bin/env python3
"""«Наши врачи» — макеты «Наши врачи» (1789:2) и «Наши врачи — 390 (mobile)» (3553:25804).
Карточки врачей — те же, что в B.doctors() (берутся из его разметки), раскладка — сеткой по макету страницы.
Собрать: python3 tools/pages/vrachi.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build as B  # noqa: E402
import layout as S  # noqa: E402
from build import e  # noqa: E402

SLUG = "vrachi"
IMG = "/assets/img/vrachi"

FILTERS = [
    ("Направление", ["Все направления", "Пластическая хирургия", "Косметология", "Трихология", "Медицинский маникюр и педикюр"]),
    ("Клиника", ["Все клиники", "Таганская", "Новый Арбат", "Цветной бульвар", "Парк культуры"]),
]


def filters():
    # данных о принадлежности врачей направлениям и клиникам в макете нет: переключается только активный чип (js/people.js)
    rows = []
    for label, items in FILTERS:
        chips = "".join(
            f'<button class="fchip{" is-on" if i == 0 else ""}" type="button" aria-pressed="{"true" if i == 0 else "false"}">{e(t)}</button>'
            for i, t in enumerate(items))
        rows.append(f'<div class="vf__row"><span class="vf__label">{e(label)}</span>'
                    f'<div class="vf__chips track js-filter" role="group" aria-label="{e(label)}">{chips}</div></div>')
    return f'<div class="vf js-reveal" style="--i:1">{"".join(rows)}</div>'


def doctors():
    cards = re.findall(r'<article class="doc\b.*?</article>', B.doctors(), re.S)
    return f'''<section class="vlist"><h2 class="sr-only">Список врачей</h2>
  <div class="docs docs--list wrap">{"".join(cards)}</div>
  <div class="vlist__more wrap"><button class="btn btn--secondary vlist__btn" type="button">Показать ещё</button></div>
</section>'''


def team():
    return f'''<section class="team wrap">
  <div class="team__photo js-reveal js-reveal--fade"><picture><source media="(max-width: 767px)" srcset="{IMG}/team-m.webp"><img src="{IMG}/team.webp" alt="Врачи ОН КЛИНИК" loading="lazy" width="2400" height="1056"></picture></div>
</section>'''


def build():
    content = "\n".join([
        S.phead("Врачи", [("врачи", None)], extra=filters()),
        doctors(),
        team(),
        B.cta(),
        B.addresses(),
    ])
    return f"{SLUG}.html", S.page("Наши врачи — ОН КЛИНИК", content, css=["css/people.css"], js=["js/people.js"],
                                  main_class="people vrachi", desc="Тестовая страница ОН КЛИНИК: наши врачи.")


if __name__ == "__main__":
    name, html = build()
    (Path(__file__).resolve().parent.parent.parent / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
