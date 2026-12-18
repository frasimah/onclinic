#!/usr/bin/env python3
"""Страница кейса. Макет «страница кейса — 1920» (3007:40062) / «Страница кейса — 390 (mobile)» (3546:14287).
Собрать: python3 tools/pages/keis.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as B  # noqa: E402
import layout as S  # noqa: E402
import _cases as C  # noqa: E402
from build import NB, e  # noqa: E402
from routes import R  # noqa: E402

SLUG = "keis"
IMG = "/assets/img/keis"
TITLE = "Разбор кейса по увеличению груди"
LEAD = (f"Сегодня делимся с вами историями преображения пациенток{NB}Глебовой Юлии Борисовны, нашего ведущего пластического хирурга. "
        f"С Глебовой Юлией Борисовной вы можете{NB}проконсультироваться бесплатно{NB}до конца месяца по вопросу маммопластики, "
        "записавшись по телефону контакт-центра +7 (495) 266-85-71.")
CAP1 = "Результат операции по увеличению груди имплантами – фото до и после."
NOTE7 = "Фото после сделаны спустя семь месяцев после операции."
NOTE8 = "Фото после сделаны спустя восемь месяцев после операции."

INTRO = (f"Лето уже совсем близко, и многие женщины начинают активную подготовку к пляжному сезону, чтобы чувствовать себя уверенно "
         f"и привлекательно в открытых купальниках. Есть две основные причины роста числа обращений пациенток к пластическим хирургам "
         f"по поводу{NB}маммопластики{NB}(увеличения, уменьшения, подтяжки груди) в преддверии лета – это уже сложившаяся из года в год "
         f"тенденция по наблюдениям врачей.")
REASONS = [
    ("01", f"Природа одаривает пышными формами далеко не всех, и если одни спокойно принимают свой небольшой бюст, то другие испытывают "
           f"из-за этого серьезные комплексы. Пластический хирург в этом случае порекомендует{NB}увеличение груди{NB}с помощью "
           f"эргономичных современных имплантов либо с помощью собственного жира (липофилинг)."),
    ("02", f"Многие женщины после родов и периода кормления, либо с возрастом (после 30 лет) отмечают признаки птоза, потери грудью "
           f"упругости, объема, формы. Факторы возникновения проблемы могут быть разными, иногда это индивидуальные особенности строения "
           f"фигуры и кожи. Пластическая хирургия помогает и в таких случаях: врач предложит{NB}подтяжку груди с моделированием формы."),
]
ACCENT = ("Увеличение груди стабильно входит в ТОП самых популярных женских запросов в весенне-летнее время. Выглядеть женственно "
          "и сексуально в купальнике для многих значит очень многое.")
AFTER = ("Современные девушки не хотят мириться с ситуацией и отправляются на консультацию к пластическому хирургу, чтобы наконец "
         "стать обладательницами гармоничной фигуры и блистать на пляже без тени смущения.")

PATIENTS = [
    ("p1", 635, 445, NOTE7, CAP1, "Пациентка 1.", [
        "Молодая и стройная девушка обратилась к пластическому хирургу Глебовой Юлии Борисовне с просьбой помочь ей обрести красивую "
        "«аппетитную» грудь к лету. Пациентке было проведено эндопротезирование молочных желез.",
        "Выбраны импланты анатомической формы. Результат операции естественный – пациентке очень нравится. Период реабилитации "
        "прошел легко. Фото после сделаны спустя семь месяцев после операции."],
     "После операции жизнь женщины действительно меняется: новая грудь дарит невероятную уверенность в себе и собственной "
     "привлекательности. Теперь она с нетерпением ждет каждый пляжный сезон, потому что точно знает — ее формы великолепны, "
     "и их не нужно прятать."),
    ("p2", 621, 435, NOTE8,
     "Результат операции по подтяжке груди без имплантов у пациентки пластического хирурга Ахмедовой Шоана...", "Пациентка 2.", [
        "Пациентка обратилась к Глебовой Юлии Борисовне с просьбой скорректировать молочные железы в связи с возрастными изменениями "
        "(птоз) и потерей объема, симметрии.",
        "Пациентке проведено эндопротезирование молочных желез с вертикальной подтяжкой. Фото после сделаны спустя восемь месяцев "
        "после операции. Результат пациентке нравится, он естественный, как она мечтала."],
     None),
]

LIKE = ("Согласитесь, что такая грудь позволяет чувствовать себя уверенно в любой ситуации, носить ту одежду, которая нравится "
        "и подчеркивать свои формы выгодно, обращая на себя внимание окружающих. А уверенность в себе – это успех!")
EXPERT = [
    "Современная маммопластика имплантами — это не просто пластическая операция, а тщательно спланированное вмешательство, требующее глубокого понимания анатомии, индивидуальных пропорций и особенностей тканей. Главное в работе хирурга — достичь естественного результата, при котором грудь выглядит гармонично, а не искусственно.",
    "При выборе размера и формы импланта важно учитывать не только пожелания, но и биомеханические параметры: ширину грудной клетки, толщину подкожной жировой клетчатки, эластичность кожи и симметрию тканей. Профессиональный расчет этих параметров обеспечивает не только красоту, но и долговечность результата.",
]
PRICES = [
    ("Эндопротезирование молочных желез (без стоимости имплантатов)", f"от 110{NB}270 руб.", f"220{NB}540 руб."),
    ("Эндопротезирование молочных желез с мастопексией (имплант + подтяжка)", f"от 220{NB}530 руб.", f"441{NB}060 руб."),
    ("Мастопексия (подтяжка мышц груди без импланта), 1 категория сложности", f"83{NB}650 руб.", f"167{NB}300 руб."),
    ("Реэндопротезирование молочных желез (без стоимости имплантатов)", f"380{NB}220 руб.", None),
]
AWARD_GALLERY = [
    ("/assets/img/klinika-taganskaya/aw-lotos.webp", "«Хрустальный лотос», 2025 — лучшая клиника пластической хирургии"),
    ("/assets/img/klinika-taganskaya/aw-gracia.webp", "«Грация», 2025"),
    ("/assets/img/klinika-taganskaya/aw-mysurgeon.webp", "My Surgeon, 2025"),
    ("/assets/img/klinika-taganskaya/aw-kp.webp", "Рейтинг КП, 2025"),
]
ACT = ["Обратите внимание! Консультация пластического хирурга бесплатно! Консультация вас ни к чему не обязывает, но позволит "
       "задать вопросы и снять сомнения.",
       f"Не готовы к пластике? Проконсультируйтесь с врачом-косметологом, как вы можете увеличить грудь филлерами и подтянуть кожу "
       f"с помощью инъекций (мезотерапия, биоревитализация, коллагенотерапия). При выполнении процедур в день приема,{NB}консультация "
       f"косметолога в подарок!"]

OTHER = ["c1", "c2", "c3", "c2", "c3"]  # «Другие кейсы»: 3 на экране, счётчик 1/3 — как в макете
DIRS = [("Пластическая хирургия", R["plastika"]), ("Маммопластика", R["uslugi"]), ("Увеличение груди", R["uslugi"])]


def hero():
    return f'''<div class="wrap kcrumbs">{S.crumbs([("кейсы", R["keisy"]), (TITLE, None)])}</div>
<section class="khero wrap">
  <figure class="khero__media">
    {C.compare(f"{IMG}/hero-before.webp", f"{IMG}/hero-after.webp", 477, 415, NOTE7, eager=True)}
    <figcaption class="cap muted khero__cap">{e(CAP1)}</figcaption>
  </figure>
  <div class="khero__info">
    <p class="khero__date">14.05.2026</p>
    <h1 class="khero__title js-reveal">{e(TITLE)}</h1>
    <p class="kc-txt">{e(LEAD)}</p>
    <div class="kdoc">
      <img class="kdoc__photo" src="{IMG}/doctor.webp" alt="Глебова Юлия Борисовна" width="103" height="100">
      <div class="kdoc__info">
        <p class="kdoc__label">Врач, выполнивший операцию:</p>
        <span class="kdoc__exp"><img src="/assets/icons/trophy.svg" alt="" width="20" height="20">Стаж: 26 лет</span>
        <a class="h4 kdoc__name" href="{R["vrach"]}">Глебова Юлия Борисовна</a>
        <p class="b muted kdoc__role">Пластический хирург, врач высшей категории, кандидат медицинских наук</p>
      </div>
      <a class="btn btn--secondary kdoc__btn" href="{R["vrach"]}">О враче</a>
    </div>
    <div class="khero__btns">
      <a class="btn btn--primary" href="#zapis"><span class="kc-d">Записаться на консультацию</span><span class="kc-m">Записаться</span></a>
      <a class="btn btn--secondary" href="{R["keisy"]}">Все кейсы</a>
    </div>
    <div class="khero__dirs">
      {"".join(f'<a class="kdir-btn" href="{href}">{e(label)}</a>' for label, href in DIRS)}
    </div>
  </div>
</section>'''


def why():
    cards = "".join(f'<div class="kwhy__card js-reveal" style="--i:{i}"><span class="kwhy__num">{n}</span><p class="kc-txt">{e(t)}</p></div>'
                    for i, (n, t) in enumerate(REASONS))
    return f'''<section class="kwhy kline wrap">
  <p class="kwhy__intro js-reveal">{e(INTRO)}</p>
  <div class="kwhy__cards">{cards}</div>
  <blockquote class="kquote">{e(ACCENT)}</blockquote>
  <p class="kc-txt kwhy__after">{e(AFTER)}</p>
</section>'''


def patients():
    items = []
    for key, w, h, note, cap, title, paras, quote in PATIENTS:
        ps = "".join(f'<p class="kc-txt">{e(p)}</p>' for p in paras)
        q = f'<blockquote class="kquote kquote--pat">{e(quote)}</blockquote>' if quote else ""
        items.append(f'''<article class="kpat__item">
    <figure class="kpat__media">
      {C.compare(f"{IMG}/{key}-before.webp", f"{IMG}/{key}-after.webp", w, h, note)}
      <figcaption class="cap muted">{e(cap)}</figcaption>
    </figure>
    <div class="kpat__text"><h2 class="h3 js-reveal">{e(title)}</h2>{ps}{q}</div>
  </article>''')
    return f'<section class="kpat kline wrap">{"".join(items)}</section>'


def like():
    acts = "".join(f'<p class="b">{e(t)}</p>' for t in ACT)
    return f'''<section class="klike kline wrap">
  <div class="klike__text"><h2 class="h2 js-reveal">Вам нравится результат?</h2><p class="kc-txt">{e(LIKE)}</p></div>
  <div class="klike__box js-reveal">
    <div class="klike__copy"><h3 class="klike__title">Довольно ждать, пора действовать!</h3><div class="klike__ps">{acts}</div></div>
    <a class="btn btn--primary" href="#zapis">Записаться на консультацию</a>
  </div>
</section>'''


def other():
    cards = "".join(C.card(k, more=False, reveal=False) for k in OTHER)
    desktop = f'''<section class="kother js-carousel">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Другие кейсы</h2>{B.snav("Другие кейсы")}</div>
  <div class="track kother__track js-track">{cards}</div>
  <div class="sec-btn wrap"><a class="btn btn--secondary" href="{R["keisy"]}">Смотреть все кейсы</a></div>
</section>'''
    # на телефоне в макете — блок «Примеры работ» Главной под заголовком «Другие кейсы»
    mobile = (B.cases().replace('<section class="sec-line js-carousel">', '<section class="sec-line kother-m js-carousel">', 1)
              .replace(">Примеры работ<", ">Другие кейсы<").replace('aria-label="Примеры работ:', 'aria-label="Другие кейсы:'))
    return desktop + "\n" + mobile


def expert():
    ps = "".join(f'<p class="kexpert__p">{e(p)}</p>' for p in EXPERT)
    return f'''<section class="kexpert kline wrap">
  <h2 class="h2 kexpert__title js-reveal">Экспертное мнение врача</h2>
  <div class="kexpert__body js-reveal" style="--i:1">{ps}</div>
  <hr class="kexpert__rule">
  <div class="kexpert__doc js-reveal" style="--i:2">
    <img class="kexpert__photo" src="/assets/img/doc3.webp" alt="Зиятдинов Халиль Камилевич" width="160" height="232" loading="lazy">
    <p class="bl kexpert__name">Зиятдинов Халиль Камилевич</p>
    <p class="b muted">Пластический хирург</p>
  </div>
</section>'''


def patient_review():
    return f'''<section class="krev sec-line">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Отзыв пациента</h2></div>
  <div class="wrap">
    <article class="krev__card js-reveal">
      <div class="krev__head">
        <span class="krev__ava" aria-hidden="true">И</span>
        <div class="krev__meta">
          <p class="h4">Ирина</p>
          <p class="cap muted">25 сентября 2023</p>
        </div>
        <span class="krev__tag">Маммопластика</span>
      </div>
      <p class="b krev__text">Доктор Еременко проводил мне маммопластику в марте 23 года. Все прошло благополучно, швы спустя 3 месяца тоненькие и едва заметны. Формой я осталась довольна, хотя случай мой был непростой — грудь с асимметрией. Врач рекомендовал анатомические импланты, хотя я изначально шла за круглыми. Но я очень рада что послушала врача, сейчас понимаю, что так намного лучше с моей фигурой. Исправно хожу на осмотры. Мне и врачу получившийся результат нравится.</p>
      <p class="b krev__doc"><span class="muted">Врач:</span> <a href="{R["vrach"]}">Еременко Валерий Сергеевич</a></p>
    </article>
  </div>
</section>'''


def prices():
    items = "".join(
        f'''<div class="kprice__item js-reveal" style="--i:{i}">
      <h3 class="h4">{e(name)}</h3>
      <p class="kprice__val"><span class="h3{" kprice__sale" if old else ""}">{e(price)}</span>{f'<s class="bl muted">{e(old)}</s>' if old else ''}</p>
    </div>''' for i, (name, price, old) in enumerate(PRICES)
    )
    return f'''<section class="kprice sec-line">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Стоимость услуг</h2></div>
  <div class="kprice__grid wrap">{items}</div>
</section>'''


def clinic_trust():
    awards_html = B.awards().replace(
        '<div class="awards wrap">',
        '<div class="sec-head wrap"><h2 class="h2 js-reveal">Достижения и награды клиники</h2></div>\n  <div class="awards wrap">',
        1,
    )
    gal = "".join(
        f'<figure class="kaw-card"><div class="kaw-card__media"><img src="{img}" alt="{e(cap)}" loading="lazy" width="336" height="252"></div><figcaption class="b muted">{e(cap)}</figcaption></figure>'
        for img, cap in AWARD_GALLERY
    )
    gallery_html = f'<div class="kaw-grid wrap">{gal}</div>'
    stats_html = B.stats().replace(
        '<div class="stats wrap ',
        '<div class="sec-head wrap"><h2 class="h2 js-reveal">Почему выбирают нас</h2></div>\n  <div class="stats wrap ',
        1,
    )
    tour = f'<div class="sec-btn wrap ktour"><a class="btn btn--secondary" href="{R["klinika"]}">Смотреть 3D-тур</a></div>'
    return awards_html + "\n" + gallery_html + "\n" + stats_html + "\n" + tour


def build():
    content = "\n".join([hero(), why(), expert(), patients(), patient_review(), prices(), clinic_trust(), like(), B.cta(), other(), B.addresses()])
    return f"{SLUG}.html", S.page(f"{TITLE} — ОН КЛИНИК", content, css=["css/cases.css"], js=["js/cases.js"],
                                  main_class="page--keis", desc=f"{TITLE}: фото до и после, истории пациенток.")


if __name__ == "__main__":
    name, html = build()
    (Path(__file__).resolve().parent.parent.parent / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
