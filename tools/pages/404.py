#!/usr/bin/env python3
"""404 — по макету «404 — 1920» (2068:5200) / «404 — 390 (mobile)» (3559:10564). Собрать: python3 tools/pages/404.py
Файл 404.html Vercel и tools/serve.py отдают на любой неизвестный адрес (в том числе вложенный), поэтому пути — от корня."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _info import CSS, JS, B, R, S, by_label, e, write  # noqa: E402

SLUG = "404"
TEXT = "Бывает: услугу переименовали или страница переехала. Ничего страшного — сейчас найдём вместе. Введите название услуги, процедуры или врача."
PLACEHOLDER = "Например: биоревитализация, блефаропластика, косметолог"
LINKS = ["Услуги", "Пластическая хирургия", "Косметология", "Наши врачи", "Кейсы", "Отзывы", "Новости", "Вакансии", "Адреса клиник"]


PROMOS = [
    ("promo1", "RF-лифтинг Morpheus 8", "со скидкой до 50%", R["novost"]),
    ("promo2", "Композитный SMAS-лифтинг", "со скидкой 50%", R["novost"]),
    ("promo1", "Блефаропластика «под ключ»", "от 63 250 ₽", R["blefaroplastika"]),
]


def lost():
    # поиска на сайте нет: форма никуда не уходит (js/info.js — preventDefault)
    promo_items = "".join(
        f'<a class="promo__item" href="{href}"><img src="/assets/img/{p}.webp" alt="" width="80" height="100"><span>{e(a)}<br><b>{e(b)}</b></span></a>'
        for p, a, b, href in PROMOS
    )
    return f'''<section class="nf wrap">
  {S.crumbs([("страница не найдена", None)])}
  <div class="nf__grid">
    <div class="nf__main">
      <p class="nf__code" aria-hidden="true">404</p>
      <h1 class="info-h2 nf__title js-reveal">Кажется, мы потеряли эту страницу</h1>
      <p class="bl nf__text js-reveal" style="--i:1">{e(TEXT)}</p>
      <form class="nf-search js-search js-reveal" role="search" action="#" style="--i:2">
        <label class="nf-search__field"><input type="search" name="q" placeholder=" " aria-label="Поиск по сайту" autocomplete="off"><span class="nf-search__ph" aria-hidden="true">{e(PLACEHOLDER)}</span></label>
        <button class="btn btn--primary nf-search__btn" type="submit">Найти</button>
      </form>
      <a class="btn btn--secondary nf__home" href="/">На главную</a>
    </div>
    <div class="nf-promos js-reveal" style="--i:2">
      <h2 class="h4 nf-promos__h">Посмотрите, какие акции у нас есть</h2>
      <div class="promo js-carousel">
        <div class="promo__head"><span class="h4">Акции</span>{B.snav("Акции")}</div>
        <div class="promo__list track js-track">{promo_items}</div>
      </div>
      <a class="btn btn--secondary nf-promos__all" href="{R['akcii']}">Все акции</a>
    </div>
  </div>
</section>'''


def go():
    items = "".join(f'<li><a class="nf-go__link" href="{by_label(t)}">{e(t)}</a></li>' for t in LINKS)
    return f'''<section class="sec-line nf-go">
  <div class="wrap">
    <h2 class="nf-go__lbl">Куда можно перейти</h2>
    <ul class="nf-go__list js-reveal">{items}</ul>
    <a class="btn btn--secondary nf-go__all" href="{R['uslugi']}">Все услуги клиники</a>
  </div>
</section>'''


def build():
    content = "\n".join([lost(), go(), B.cta()])
    html = S.page("404 — ОН КЛИНИК", content, css=CSS, js=JS, main_class="info info--404")
    # общие блоки ссылаются на картинки относительно (assets/…) — на вложенных адресах это ломается
    html = html.replace('src="assets/', 'src="/assets/').replace('srcset="assets/', 'srcset="/assets/')
    return f"{SLUG}.html", html


if __name__ == "__main__":
    write(build)
