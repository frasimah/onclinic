#!/usr/bin/env python3
"""Лицензии — по макету «Лицензии — 1920» (2068:4806) / «— 390 (mobile)» (3558:31469). Собрать: python3 tools/pages/licenzii.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _info import CSS, S, e, shead, write  # noqa: E402

SLUG = "licenzii"
IMG = f"/assets/img/{SLUG}"
LEAD = "ОН КЛИНИК работает на основании действующей лицензии на осуществление медицинской деятельности № ЛО-77-01-004856. Все документы и приложения к лицензии доступны для ознакомления."
# первый скан — тот же документ, что license.webp на Главной (там исходник крупнее), остальные — из макета
DOCS = [
    ("Лицензия на осуществление медицинской деятельности", "/assets/img/license.webp"),
    ("Приложение к лицензии — перечень работ и услуг", f"{IMG}/lic02.webp"),
    ("Выписка из реестра лицензий", f"{IMG}/lic03.webp"),
    ("Свидетельство о государственной регистрации", f"{IMG}/lic04.webp"),
    ("Устав организации", f"{IMG}/lic05.webp"),
    ("Реквизиты организации", f"{IMG}/lic06.webp"),
    ("Приложение к лицензии, стр. 2", f"{IMG}/lic07.webp"),
    ("Приложение к лицензии, стр. 3", f"{IMG}/lic08.webp"),
    ("Приложение к лицензии, стр. 4", f"{IMG}/lic09.webp"),
    ("Приложение к лицензии, стр. 5", f"{IMG}/lic10.webp"),
]
NOTE = "Сканы лицензий загружены с сайта клиники. Файлы PDF — от заказчика."
AWARDS = [
    ("2016", "Лучшая клиника пластической хирургии", "Международная премия Diamond Beauty"),
    ("2019", "Лауреат национальной премии «Наследие страны»", "За вклад в медицинские социальные проекты"),
    ("2015", "Лучшая клиника пластической хирургии", "Международная премия"),
    ("—", "Лучший многопрофильный медицинский центр", "Премия «Хрустальный лотос»"),
]


def docs():
    cards = "".join(f'''<article class="lc-doc js-reveal" style="--i:{i % 5}">
      <button class="lc-scan js-zoom" type="button" data-zoom="{src}" aria-label="Увеличить: {e(t)}"><img src="{src}" alt="{e(t)}" loading="lazy" width="624" height="884"></button>
      <h2 class="b lc-doc__title">{e(t)}</h2>
      <a class="btn btn--secondary lc-doc__dl" href="#"><span class="info-d">Скачать PDF</span><span class="info-m">Скачать pdf</span></a>
    </article>''' for i, (t, src) in enumerate(DOCS))
    return f'''<section class="wrap lc-docs-sec">
  <div class="lc-grid">{cards}</div>
  <p class="bl muted lc-note">{e(NOTE)}</p>
</section>
<div class="lightbox js-lightbox" aria-hidden="true"><img src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt="Лицензия"><button class="lightbox__close" type="button" aria-label="Закрыть">×</button></div>'''


def awards():
    items = "".join(f'<li class="js-reveal" style="--i:{i % 2}"><span class="info-cap">{e(y)}</span><h3 class="h4">{e(t)}</h3><p class="bl muted">{e(d)}</p></li>'
                    for i, (y, t, d) in enumerate(AWARDS))
    return f'''<section class="sec-line lc-aw-sec">{shead("Награды и премии", 100, 40)}
  <div class="wrap"><ul class="lc-aw">{items}</ul></div>
</section>'''


def build():
    content = "\n".join([S.phead("Лицензии", [("о клинике", "#"), ("лицензии", None)], lead=LEAD), docs(), awards()])
    return f"{SLUG}.html", S.page("Лицензии — ОН КЛИНИК", content, css=CSS, main_class="info info--licenzii")


if __name__ == "__main__":
    write(build)
