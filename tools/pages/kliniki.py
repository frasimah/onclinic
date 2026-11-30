#!/usr/bin/env python3
"""Наши клиники. Тексты — дословно из макета «Наши клиники — 1920» / «— 390 (mobile)». Собрать: python3 tools/pages/kliniki.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import _places as P  # noqa: E402
import build as B  # noqa: E402
import layout as S  # noqa: E402
from build import NB, e  # noqa: E402
from routes import R  # noqa: E402

SLUG = "kliniki"
LEAD = "Шесть клиник: четыре в Москве, одна в Санкт-Петербурге и одна в Рязани. В московских филиалах — собственная операционная, стационар и кабинеты косметологии."
PHONES = ["+7 (495) 223-22-22 (многоканальный)", "+7 (495) 228-25-26"]
CLINICS = [
    ("tag", "ОН Клиник на Таганской", "м. Таганская, Марксистская",
     f"Москва, ул.{NB}Воронцовская, д.{NB}8, стр.{NB}4-6; д.{NB}13/14, стр.{NB}9", "8:00 — 21:00, ежедневно", PHONES,
     "Пластическая хирургия · Косметология · Стационар"),
    ("arb", "ОН Клиник на Новом Арбате", "м. Арбатская, Смоленская, Боровицкая, Библиотека им. Ленина",
     f"Москва, ул.{NB}Большая Молчановка, 32, стр.{NB}1", "Клиника 9:00 — 21:00, колл-центр 8:00 — 23:00",
     ["+7 (495) 223-22-22 (многоканальный)", "+7 (495) 228-25-26 · arbat@onclinic.ru"],
     "Пластическая хирургия · Косметология · Стационар"),
    ("cvet", "ОН Клиник на Цветном бульваре", "м. Цветной бульвар, Трубная",
     f"Москва, Цветной бульвар, д.{NB}30, корп.{NB}2", "8:00 — 21:00, ежедневно", PHONES,
     "Косметология · Трихология · Диагностика"),
    ("park", "ОН Клиник на Парке культуры", "м. Парк культуры",
     f"Москва, Зубовский бульвар, д.{NB}35, стр.{NB}1", "8:00 — 21:00, ежедневно", PHONES,
     "Косметология · Трихология · Диагностика"),
]
MAP_ICO = '<img src="/assets/icons/kliniki/ico-map.svg" alt="" width="30" height="30">'


def clinic(i, key, title, metro, addr, hours, phones, spec):
    rows = [("Адрес", e(addr)), ("Часы работы", e(hours)), ("Ежедневно с 9:00 до 21:00", "<br>".join(P.phone(p) for p in phones)),
            ("Специализация", e(spec))]
    dl = "".join(f"<div><dt>{e(t)}</dt><dd>{v}</dd></div>" for t, v in rows)
    return f'''<article class="pl-clinic" data-clinic="{key}" data-reveal>
      <a class="pl-clinic__photo" href="{R['klinika']}" tabindex="-1" aria-hidden="true">{P.img(SLUG, f"{key}.webp", title, 1500, 1000)}</a>
      <div class="pl-clinic__card">
        <div class="pl-clinic__info">
          <div class="pl-clinic__head"><h2 class="h3"><a href="{R['klinika']}">{e(title)}</a></h2><p class="pl-clinic__metro">{e(metro)}</p></div>
          <dl class="pl-clinic__list">{dl}</dl>
        </div>
        <div class="pl-clinic__btns">
          <a class="btn btn--primary" href="#zapis"><span class="pl-d">Записаться в этот филиал</span><span class="pl-m">Записаться</span></a>
          <a class="btn btn--secondary" href="{R['klinika']}">О клинике</a>
          <a class="pl-clinic__map" href="#karta" data-tab="{key}" aria-label="{e(title)} на карте">{MAP_ICO}</a>
        </div>
      </div>
    </article>'''


def kmap():
    """Карта клиник: те же картинки и классы, что у B.addresses(); вкладки — над списком (data-map-root на всю секцию)."""
    C = B.CLINICS
    imgs = "".join(
        f'<img class="map__img map__img--d{" is-on" if k == "all" else ""}" data-map="{k}" src="/assets/img/map-{k}.webp" alt="" loading="lazy">'
        f'<img class="map__img map__img--m{" is-on" if k == "all" else ""}" data-map="{k}" src="/assets/img/map-m-{k}.webp" alt="" loading="lazy">'
        for k in ["all"] + B.TAB_ORDER)
    pins = []
    for i, k in enumerate(["arb", "cvet", "park", "tag"]):
        c = C[k]
        big = " pin--big" if c.get("big") else ""
        pins.append(f'<button class="pin is-on{big}" type="button" data-pin="{k}" data-view="all" style="--x:{c["d"][0]}%;--y:{c["d"][1]}%;--mx:{c["m"][0]}%;--my:{c["m"][1]}%;--i:{i}"><span class="pin__dot"></span><span class="pin__label">{e(c["label"])}</span></button>')
    for k in B.TAB_ORDER:
        pins.append(f'<span class="pin pin--big" data-view="{k}" style="--x:50%;--y:50%;--mx:50%;--my:50%"><span class="pin__dot"></span></span>')

    def card(k, view, x, y, on=""):
        c = C[k]
        return f'''<div class="mcard mcard--full{on}" data-view="{view}" style="--x:{x};--y:{y};--w:320px">
      <a class="mcard__title" href="{R['klinika']}">{e(c["title"])}</a>
      <p class="mcard__row muted">{e(c["metro"])}</p><p class="mcard__row">{e(c["addr"])}</p><p class="mcard__row">{e(c["hours"])}</p>
      <a class="btn btn--primary btn--sm" href="#zapis">Записаться в этот филиал</a></div>'''
    t = C["tag"]
    cards = [card("tag", "all", "62.89%", "60.12%", " is-on"),
             f'''<div class="mcard mcard--mini is-on" data-view="all" style="--mx:23.43%;--my:26.47%">
      <div class="mini"><img src="/assets/img/clinic-tag.webp" alt="" loading="lazy"><div><a class="mcard__title" href="{R['klinika']}">{e(t["title"])}</a><p class="mcard__row">{e(t["hours"])}</p></div></div>
      <a class="btn btn--primary btn--sm" href="#zapis">Записаться</a></div>''']
    cards += [card(k, k, "52.22%", "37.3%") for k in B.TAB_ORDER]
    return f'''<div class="wrap pl-kl__map" id="karta"><div class="map" data-reveal="fade">{imgs}{"".join(pins)}{"".join(cards)}<button class="map__back" type="button" data-tab="all">←{NB}{NB}Все клиники</button></div></div>'''


def build():
    tabs = ['<button class="tab is-on" type="button" data-tab="all">Все клиники</button>'] + [
        f'<button class="tab" type="button" data-tab="{k}">{e(B.CLINICS[k]["tab"])}</button>' for k in B.TAB_ORDER]
    head = S.phead("Наши клиники", [("о клинике", "#"), ("наши клиники", None)], lead=LEAD).replace(
        'class="phead wrap"', 'class="phead wrap pl-phead"', 1)
    content = f'''{head}
<section class="pl-kl" data-map-root>
  <div class="wrap pl-kl__tabs"><div class="tabs"><span class="tabs__city">г.{NB}Москва</span><div class="tabs__list" role="tablist">{"".join(tabs)}</div></div></div>
  <div class="pl-kl__list" data-clinics>{"".join(clinic(i, *c) for i, c in enumerate(CLINICS))}</div>
  {kmap()}
</section>'''
    return f"{SLUG}.html", S.page("Наши клиники — ОН КЛИНИК", content, css=P.CSS, js=["js/places.js"], main_class="pl")


if __name__ == "__main__":
    P.write(SLUG, build()[1])
