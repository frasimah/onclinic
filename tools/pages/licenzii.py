#!/usr/bin/env python3
"""Лицензии — по макету «Лицензии — 1920» (2068:4806) / «— 390 (mobile)» (3558:31469). Собрать: python3 tools/pages/licenzii.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _info import CSS, JS, S, e, write  # noqa: E402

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
NOTE = "Сканы лицензий загружены с сайта клиники."


def docs():
    zoom = ('<span class="lc-scan__zoom" aria-hidden="true">'
            '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" '
            'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5M11 8v6M8 11h6"/></svg></span>')
    cards = []
    for i, (t, src) in enumerate(DOCS):
        cls_extra = " lc-doc--extra" if i >= 5 else (" lc-doc--extra-m" if i >= 4 else "")
        cards.append(f'''<article class="lc-doc{cls_extra} js-reveal" style="--i:{i % 5}">
      <button class="lc-scan js-zoom" type="button" data-zoom="{src}" aria-label="Увеличить: {e(t)}"><img src="{src}" alt="{e(t)}" loading="lazy" width="624" height="884">{zoom}</button>
      <h2 class="b lc-doc__title">{e(t)}</h2>
    </article>''')
    return f'''<section class="wrap lc-docs-sec">
  <div class="lc-grid">{"".join(cards)}</div>
  <div class="lc-more"><button class="btn btn--secondary js-lc-more" type="button">Показать ещё</button></div>
  <p class="bl muted lc-note">{e(NOTE)}</p>
</section>
<div class="lightbox js-lightbox" aria-hidden="true"><img src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt="Лицензия"><button class="lightbox__close" type="button" aria-label="Закрыть">×</button></div>'''


def build():
    content = "\n".join([S.phead("Лицензии", [("о клинике", "#"), ("лицензии", None)], lead=LEAD), docs()])
    return f"{SLUG}.html", S.page("Лицензии — ОН КЛИНИК", content, css=CSS, js=JS, main_class="info info--licenzii")


if __name__ == "__main__":
    write(build)
