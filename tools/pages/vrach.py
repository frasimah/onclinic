#!/usr/bin/env python3
"""Страница врача — макеты «Врач — 1920» (2983:37704) и «Врач — 390 (mobile)» (3553:26586).
Тексты — дословно из макета. Общие блоки (кейсы, отзывы, лицензии, запись, адреса) — из build.py.
Собрать: python3 tools/pages/vrach.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build as B  # noqa: E402
import layout as S  # noqa: E402
from build import ARR, NB, e, snav  # noqa: E402
from routes import R, by_label  # noqa: E402

SLUG = "vrach"
IMG = "/assets/img/vrach"
ICO = "/assets/icons/vrach"

NAME = "Еременко Валерий Сергеевич"
EXP = "Стаж: 25 лет"
ROLE = "Пластический хирург широкого профиля, кандидат медицинских наук, заведующий отделением пластической хирургии"
REVIEWS = "67 отзывов"
QUOTE = "«Пластическая хирургия — это не способ превратить одного человека в другого. Это способ вернуть человеку его самого, убрав то лишнее, что мешает ему чувствовать себя гармонично."
SPEC = ["Блефаропластика (пластика век)", "Маммопластика", "Липосакция", "Абдоминопластика", "Пластика для мужчин", "Гинекомастия у мужчин"]
AWARDS = [
    "Победитель рейтинга лучших пластических хирургов 2015 года в номинации «Лучший пластический хирург по пластике голени»",
    "Победитель Национальной премии My Surgeon в номинации «Лучший пластический хирург по хирургической коррекции формы груди и увеличению ее объема» 2016",
]
ABOUT = [
    "Специализируется на маммопластике любой сложности, эндопротезировании молочных желез, пластике тела.",
    "Выполняет пластические операции на лице: блефаропластика верхних и нижних век классическая, трансконъюнктивальная блефаропластика, липосакция подбородка.",
    "Пластические операции на теле: маммопластика (мастопексия (подтяжка) любой сложности, уменьшение и увеличение грудных желез с использованием различных имплантов, реэндопротезирование молочных желез), липосакция, абдоминопластика.",
    f"Выполнил более 10{NB}000 различных операций.",
]
BLOCKS = [
    ("Образование", [
        "2001-2004 гг. – Аспирантура на кафедре сердечно-сосудистой хирургии в Научном Исследовательском Институте искусственных органов и трансплантологии",
        "1999-2001 гг. – Ординатура на кафедре сердечно-сосудистой хирургии в Научном Исследовательском Институте искусственных органов и трансплантологии",
        "1993-1999 гг. – Московская медицинская академия им. И.М. Сеченова, лечебный факультет, г. Москва",
    ]),
    ("Повышение квалификации", [
        "2020 г. – Сертификационный курс по специальности \"Пластическая хирургия\", АНО ДПО \"Академия медицинского образования\"",
        "2010 г. – Казанская Государственная Медицинская Академия, кафедра онкологии и хирургии, Трансаксиллярная видеоассистированная аугментационная маммопластика",
        "2007 г. – РУДН, факультет повышения квалификации медработников, специальность Хирургия",
        "2006 г. – Валлекс М, Контурная пластика RestylaneSubQ",
    ]),
    ("Участие в профессиональных объединениях\nи конференциях", [
        "2011 г. – 16 World Congress of International Confederation for Plastic, Reconstructive and Aesthetic Surgery, Vancouver",
        "2010 г. – Allergan, конференция Академии Аллерган",
    ]),
    ("Научная деятельность", [
        "2005 г. – защитил кандидатскую диссертацию, которую посвятил проблемам профилактики осложнений при липосакции и абдоминопластике.",
    ]),
]
PRICE = f"от 41{NB}825{NB}₽"
OLD = f"319{NB}390 руб."
PRICES = [("Маммопластика (пластика груди)", PRICE, OLD), ("Липосакция", PRICE, OLD), ("Абдоминопластика", PRICE, OLD), ("Круропластика", PRICE, OLD)]
PROMOS = [
    ("/assets/img/plasticheskaya-hirurgiya/ak1.webp", "до 31 августа", "Грудь «под ключ»", f"260{NB}000{NB}₽", f"380{NB}000{NB}₽", R["lending"]),
    ("/assets/img/plasticheskaya-hirurgiya/ak2.webp", "до 31 августа", "Ринопластика «под ключ»", f"199{NB}000{NB}₽", f"395{NB}430{NB}₽", R["novost"]),
    ("/assets/img/plasticheskaya-hirurgiya/ak3.webp", "до 31 августа", "Блефаропластика −20%", f"63{NB}250{NB}₽", f"126{NB}500{NB}₽", R["novost"]),
]
PROBLEMS = [
    ("Маммопластика", "Увеличение и коррекция формы грудных желёз", R["plastika"]),
    ("Блефаропластика", "Устраняем морщины, мешки и асимметрию век", R["blefaroplastika"]),
    ("Липосакция", "Удаление локальных жировых отложений", R["plastika"]),
    ("Абдоминопластика", "Плоский живот и подтянутая кожа", R["plastika"]),
    ("Риносептопластика", "Комбинированное вмешательство для одновременной коррекции формы и функции", R["rinoplastika"]),
]
ACHIEVEMENTS = [
    ("/assets/img/klinika-taganskaya/aw-lotos.webp", "Премия «Хрустальный лотос» — лучшая клиника пластической хирургии"),
    ("/assets/img/klinika-taganskaya/aw-gracia.webp", "Международная премия «Грация» в области красоты и здоровья"),
    ("/assets/img/klinika-taganskaya/aw-mysurgeon.webp", "Национальная премия My Surgeon в области пластической хирургии"),
    ("/assets/img/klinika-taganskaya/aw-kp.webp", "Рейтинг «Комсомольской правды» — лучшие клиники и специалисты"),
    ("/assets/img/klinika-taganskaya/aw-minzdrav.webp", "Благодарность Министерства здравоохранения РФ"),
]
VIDEOS = [("video1", "Реэндопротезирование молочных желез. Замена имплантов в ОН КЛИНИК"), ("video2", "Уменьшение груди")]

ARR12 = '<svg class="arr12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 10 10 2M10 8V2H4" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"/></svg>'
LAUREL_L = '<img src="/assets/img/laurel-l.webp" alt="" width="44" height="74">'
LAUREL_R = '<img src="/assets/img/laurel-r.webp" alt="" width="44" height="74">'


def head():
    spec = "".join(f'<a class="dr-spec__item" href="{by_label(t)}">{e(t)}{ARR12}</a>' for t in SPEC)
    awards = "".join(f'<div class="dr-award">{LAUREL_L}<p>{e(t)}</p>{LAUREL_R}</div>' for t in AWARDS)
    return f'''<section class="dr-head wrap">
  {S.crumbs([("врачи", R["vrachi"]), (NAME, None)])}
  <div class="dr-head__grid">
    <div class="dr-side">
      <div class="dr-photo"><img src="{IMG}/photo.webp" alt="{e(NAME)}" width="580" height="696" fetchpriority="high"></div>
      <a class="btn btn--primary" href="#zapis">Записаться на прием</a>
    </div>
    <div class="dr-main">
      <div class="dr-top">
        <div class="dr-top__head">
          <span class="doc__exp"><img src="/assets/icons/trophy.svg" alt="" width="20" height="20">{e(EXP)}</span>
          <h1 class="h1 js-reveal">{e(NAME)}</h1>
          <p class="b muted">{e(ROLE)}</p>
        </div>
        <a class="btn btn--secondary dr-rev" href="{R['otzyvy']}">{e(REVIEWS)} {ARR}</a>
        <p class="dr-metro"><span class="dr-metro__lbl">Ведёт приём:</span><i class="dr-metro__dot" aria-hidden="true"></i>м.{NB}Арбатская</p>
      </div>
      <div class="dr-spec"><h2 class="h4">Специализация</h2><div class="dr-spec__list">{spec}</div></div>
      <div class="dr-awards track">{awards}</div>
    </div>
  </div>
  <blockquote class="dr-quote js-reveal"><img src="{ICO}/quote.svg" alt="" width="50" height="40"><p class="h3">{e(QUOTE)}</p></blockquote>
</section>'''


def about():
    text = "".join(f"<p>{e(p)}</p>" for p in ABOUT)
    blocks = [f'<div class="dr-block dr-block--wide js-reveal"><h2 class="h3">О враче</h2><div class="b dr-text">{text}</div></div>']
    for i, (title, items) in enumerate(BLOCKS):
        t = "<br>".join(e(x) for x in title.split("\n"))
        li = "".join(f"<li>{e(x)}</li>" for x in items)
        blocks.append(f'<div class="dr-block js-reveal" style="--i:{i % 2}"><h2 class="h3">{t}</h2><ul class="b dr-list">{li}</ul></div>')
    return f'<section class="dr-about wrap">{"".join(blocks)}</section>'


def prices():
    rows = ['<li class="dr-price__row dr-price__row--one"><span class="bl dr-price__name">Первичный прием</span><span class="h4">0 ₽</span></li>']
    for name, price, old in PRICES:
        rows.append(f'''<li class="dr-price__row"><span class="bl dr-price__name">{e(name)}</span>
      <span class="dr-price__cost"><span class="h4 dr-price__sale">{price}</span><s class="dr-price__old">{old}</s></span>
      <a class="btn btn--secondary dr-price__btn" href="#zapis">Подробнее</a></li>''')
    return f'''<section class="sec-line dr-prices">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Стоимость услуг врача</h2></div>
  <div class="wrap"><ul class="dr-price">{"".join(rows)}</ul></div>
</section>'''


def promos():
    cards = "".join(f'''<article class="dr-promo js-reveal" style="--i:{i}">
      <a class="dr-promo__media" href="{href}"><img src="{img}" alt="{e(title)}" loading="lazy" width="580" height="870"></a>
      <div class="dr-promo__body">
        <span class="dr-promo__date">{e(until)}</span>
        <h3 class="h3 dr-promo__title">{e(title)}</h3>
        <p class="dr-promo__price"><span class="h4 dr-promo__sale">{price}</span><s class="dr-promo__old">{old}</s></p>
        <a class="btn btn--secondary dr-promo__btn" href="{href}">Подробнее об акции</a>
      </div>
    </article>''' for i, (img, until, title, price, old, href) in enumerate(PROMOS))
    return f'''<section class="sec-line dr-promos-sec">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Акции, в которых участвует врач</h2></div>
  <div class="dr-promos wrap">{cards}</div>
</section>'''


def problems():
    cards = "".join(f'''<article class="dr-prob js-reveal" style="--i:{i}">
      <div class="dr-prob__top">
        <h3 class="h4">{e(title)}</h3>
        <p class="b muted">{e(desc)}</p>
      </div>
      <a class="btn btn--secondary dr-prob__btn" href="{href}">Подробнее</a>
    </article>''' for i, (title, desc, href) in enumerate(PROBLEMS))
    return f'''<section class="sec-line dr-probs-sec js-carousel">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Какие проблемы решает врач</h2>{snav("Какие проблемы решает врач")}</div>
  <div class="track dr-probs js-track">{cards}</div>
</section>'''


def achievements():
    cards = "".join(f'''<figure class="dr-ach-card">
      <img src="{img}" alt="{e(alt)}" loading="lazy" width="336" height="252">
    </figure>''' for img, alt in ACHIEVEMENTS)
    return f'''<section class="sec-line dr-ach-sec js-carousel">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Награды и достижения</h2>{snav("Награды и достижения")}</div>
  <div class="track dr-ach js-track">{cards}</div>
</section>'''


def videos():
    play = f'<span class="dr-vid__play"><img src="{ICO}/play.svg" alt="" width="19" height="20"></span>'
    cards = "".join(f'''<article class="dr-vid">
      <a class="dr-vid__media" href="{R['video']}" aria-label="Видео: {e(t)}"><img src="{IMG}/{img}.webp" alt="" loading="lazy" width="885" height="498">{play}</a>
      <div class="dr-vid__body"><h3 class="h4">{e(t)}</h3><a class="dr-vid__doc" href="{R['vrach']}"><span>Врач: {e(NAME)}</span>{ARR}</a></div>
    </article>''' for img, t in VIDEOS)
    return f'''<section class="sec-line dr-vids-sec js-carousel">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Видео с участием врача</h2>{snav("Видео с участием врача")}</div>
  <div class="track dr-vids js-track">{cards}</div>
</section>'''


def reviews():
    # кнопку «Все отзывы» переносим прямо под отзывы — над блоком рейтингов .trust
    html = B.reviews()
    m = re.search(r'(\s*<div class="sec-btn wrap">.*?</div>)', html, flags=re.S)
    if m:
        btn = m.group(1)
        html = html.replace(btn, "", 1).replace('\n  <ul class="trust wrap">', f'{btn}\n  <ul class="trust wrap">', 1)
    return html


def diplomas():
    # блок «Лицензии» Главной под заголовком макета; кнопки «Все лицензии» в макете врача нет
    html = B.licenses().replace('<h2 class="h2 js-reveal">Лицензии</h2>', '<h2 class="h2 js-reveal">Дипломы и сертификаты</h2>')
    html = html.replace('aria-label="Лицензии:', 'aria-label="Дипломы и сертификаты:')
    html = html.replace('class="sec-line lics-wrap js-carousel"', 'class="sec-line lics-wrap lics-wrap--dipl js-carousel"')
    return re.sub(r'\s*<div class="sec-btn wrap">.*?</div>', "", html, count=1, flags=re.S)


def build():
    content = "\n".join([head(), about(), prices(), promos(), problems(), B.cases(), videos(), reviews(), diplomas(), achievements(), B.cta(), B.addresses()])
    return f"{SLUG}.html", S.page(f"{NAME} — ОН КЛИНИК", content, css=["css/people.css"], main_class="people vrach",
                                  desc="Тестовая страница ОН КЛИНИК: врач.", preload=f"{IMG}/photo.webp")


if __name__ == "__main__":
    name, html = build()
    (Path(__file__).resolve().parent.parent.parent / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
