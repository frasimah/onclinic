#!/usr/bin/env python3
"""Лендинг «Акция „Грудь под ключ“». Макет «ЛЕНДИНГ · Акция «Грудь под ключ» — 1920» (4179:12436 на Ready concept).
Собрать: python3 tools/pages/akciya-grud-pod-klyuch.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as B  # noqa: E402
import layout as S  # noqa: E402
import _cases as C  # noqa: E402
from build import NB, e  # noqa: E402
from routes import R  # noqa: E402

SLUG = "akciya-grud-pod-klyuch"
IMG = f"/assets/img/{SLUG}"

PACKAGE = [
    ("01", "Импланты премиум-класса", "Анатомические или круглые с официальным паспортом и пожизненной гарантией производителя. Подбор на консультации."),
    ("02", "Операция и общий наркоз", "Работа хирурга, ассистента и анестезиолога в собственной операционной клиники с круглосуточным мониторингом."),
    ("03", "Предоперационное обследование", "Анализы крови, коагулограмма, ВИЧ и гепатиты, ЭКГ, флюорография, приёмы терапевта и анестезиолога."),
    ("04", "Сутки в стационаре", "Индивидуальная палата, 3-разовое питание, обезболивание и наблюдение дежурного врача и медсестры 24/7."),
    ("05", "Компрессионное бельё", "Медицинский послеоперационный бюстгальтер подбирается заранее по вашим меркам и выдаётся сразу после операции."),
    ("06", "Контрольные осмотры и перевязки", "Все плановые перевязки, снятие швов на 7–10-й день и наблюдение хирурга до полного восстановления."),
]

STEPS = [
    ("ШАГ 01", "Заявка и бронь", "Оставьте заявку или позвоните и назовите акцию «Грудь под ключ». Перезвоним за 15 минут."),
    ("ШАГ 02", "Приём хирурга", "Бесплатная консультация, осмотр и 3D-моделирование результата. Врач подтвердит участие в акции."),
    ("ШАГ 03", "Фиксация цены", f"Сумма 260{NB}000{NB}₽ или рассрочка 0% до 12 мес. закрепляются в договоре без доплат в процессе."),
    ("ШАГ 04", "Анализы и дата", "Базовые анализы сдаёте за 1 день в клинике и выбираете удобную дату на Таганской или Новом Арбате."),
]

CASES = [
    ("/assets/img/keis/hero-before.webp", "/assets/img/keis/hero-after.webp", 477, 415, "Через 7 месяцев после операции", "Пластика тела, увеличение груди (анатомические импланты)", "Глебова Юлия Борисовна"),
    ("/assets/img/keis/p1-before.webp", "/assets/img/keis/p1-after.webp", 635, 445, "Через 6 месяцев после операции", "Пластика тела, эндопротезирование молочных желёз", "Глебова Юлия Борисовна"),
    ("/assets/img/keis/p2-before.webp", "/assets/img/keis/p2-after.webp", 621, 435, "Через 8 месяцев после операции", "Пластика тела, увеличение груди с вертикальной подтяжкой", "Глебова Юлия Борисовна"),
]

TERMS = [
    ("Срок действия", "с 1 по 31 августа 2026 года (при записи до 31 августа акционная цена фиксируется на 30 дней)"),
    ("Клиники", "ОН КЛИНИК на Таганской (ул. Воронцовская, 8) и на Новом Арбате"),
    ("Цена по акции", f"260{NB}000{NB}₽ вместо 380{NB}000{NB}₽ — фиксированная экономия 120{NB}000{NB}₽"),
    ("Рассрочка 0%", f"до 12 месяцев без переплаты (от 21{NB}667{NB}₽/мес), оформление в клинике за 15 минут"),
    ("Как получить", "сообщить об акции «Грудь под ключ» администратору при записи или хирургу на консультации"),
    ("Гарантии и вычет", "официальный паспорт и пожизненная гарантия на импланты, справка для налогового вычета 13%"),
    ("Ограничения", "не суммируется с другими акциями и скидками; хирург Майский И. А. в акции не участвует"),
]

SERVICES = [
    ("Маммопластика (пластика груди)", f"от 83{NB}650{NB}₽", R["plastika"]),
    ("Увеличение груди", f"от 110{NB}270{NB}₽", R["plastika"]),
    ("Мастопексия (подтяжка груди)", "по запросу", R["plastika"]),
    ("Коррекция формы ареолы", "по запросу", R["plastika"]),
]

FAQ = [
    ("Что точно входит в 260 000 ₽ и возможны ли доплаты после консультации?",
     "В стоимость 260 000 ₽ включены импланты премиум-класса, операция, общий наркоз, базовые предоперационные анализы, сутки в стационаре, компрессионное бельё и все контрольные осмотры. Дополнительные обследования или сопутствующие коррекции согласуются заранее до подписания договора.", True),
    ("Можно ли зафиксировать цену по акции сейчас, а операцию сделать в следующем месяце?",
     "Да, при записи на консультацию до 31 августа 2026 года акционная стоимость 260 000 ₽ фиксируется в договоре на 30 дней.", False),
    ("Как оформить рассрочку 0% на 12 месяцев и какие документы понадобятся?",
     "Рассрочка без переплаты оформляется прямо в клинике за 15 минут — достаточно паспорта РФ. Ежемесячный платёж составит от 21 667 ₽/мес.", False),
    ("Какие хирурги участвуют в акции и можно ли оформить налоговый вычет 13%?",
     "В акции участвуют ведущие пластические хирурги клиники — Еременко В. С. и Глебова Ю. Б. После операции мы выдаём полный пакет документов для оформления социального налогового вычета 13%.", False),
]

OTHER_PROMOS = [
    ("/assets/img/akcii/p03.webp", "Маммопластика со скидкой 50%", "Увеличение, уменьшение или подтяжка груди со скидкой 50% до 30 сентября.", "до 30 сентября 2026", R["novost"]),
    ("/assets/img/akcii/p04.webp", "Блефаропластика", f"Омоложение глаз — от 63{NB}250{NB}₽ вместо 126{NB}500{NB}₽.", "до 30 сентября 2026", R["novost"]),
    ("/assets/img/akcii/p19.webp", "Омоложение Heleo 4", f"«Всё лицо» — 7{NB}480{NB}₽, «лицо + шея» — 9{NB}090{NB}₽. Без реабилитации.", "до 30 сентября 2026", R["novost"]),
]


def head(title, sub=None):
    s = f'<p class="lsub">{e(sub)}</p>' if sub else ""
    return f'<div class="lhead"><h2 class="lh2 js-reveal">{e(title)}</h2>{s}</div>'


def hero():
    return f'''<div class="wrap lcrumbs">{S.crumbs([("акции", R["akcii"]), ("грудь «под ключ»", None)])}</div>
<section class="lhero wrap">
  <div class="lhero__text">
    <div class="lbadges">
      <span class="lbadge lbadge--dark">ТОЛЬКО С 1 ПО 31 АВГУСТА 2026</span>
      <span class="lbadge">Уникальное предложение</span>
    </div>
    <h1 class="lhero__title js-reveal">Грудь вашей мечты<br>«под ключ»</h1>
    <p class="lhero__lead">Увеличение груди с имплантами премиум-класса. Операция, наркоз, стационар и всё ведение — одной суммой, без доплат в процессе.</p>
    <div class="lprice"><span class="lprice__new">260{NB}000{NB}₽</span><s class="lprice__old">380{NB}000{NB}₽</s><span class="lbadge">ВЫГОДА 120{NB}000{NB}₽</span></div>
    <div class="lfree">
      <p class="lfree__title">Включено бесплатно до операции, рассрочка 0%</p>
      <p class="lfree__text">Консультация хирурга, 3D-моделирование результата и разбор анализов. Рассрочка 0% до 12 мес. от 21{NB}667{NB}₽/мес. Клиники на Таганской и Новом Арбате.</p>
    </div>
    <a class="btn btn--primary lhero__btn" href="#zapis">Записаться на консультацию</a>
    <p class="lnote">Консультация бесплатная и ни к чему не обязывает</p>
  </div>
  <div class="lhero__photo"><img src="/assets/img/akcii/p03.webp" alt="Акция «Грудь под ключ» в ОН КЛИНИК" width="1160" height="652" fetchpriority="high"></div>
</section>'''


def package():
    items = "".join(f'''<li class="lpack-row">
      <span class="lpack-row__n">{e(n)}</span>
      <div class="lpack-row__body">
        <h3 class="h4">{e(t)}</h3>
        <p class="lt">{e(d)}</p>
      </div>
    </li>''' for n, t, d in PACKAGE)
    return f'''<section class="lsec sec-line">
  <div class="wrap">{head("Что входит в пакет", "Всё, что нужно для операции и восстановления, уже посчитано. Доплат в процессе нет.")}</div>
  <div class="lpack-ed wrap">
    <div class="lpack-ed__photo"><img src="{IMG}/hero.webp" alt="Пакет увеличения груди в ОН КЛИНИК" width="848" height="1264" loading="lazy"></div>
    <div class="lpack-ed__main">
      <ol class="lpack-list">{items}</ol>
      <p class="lpack-ed__note"><strong>Оплачивается отдельно:</strong> дополнительные обследования по индивидуальным медицинским показаниям, консультации узких специалистов и сопутствующие коррекции (например, мастопексия при выраженном птозе) — рассчитываются отдельно и согласуются до подписания договора.</p>
    </div>
  </div>
</section>'''


def steps():
    items = "".join(f'''<li class="lstep js-reveal" style="--i:{i}">
      <span class="lstep__n">{e(n)}</span>
      <h3 class="h4">{e(t)}</h3>
      <p class="lt">{e(d)}</p>
    </li>''' for i, (n, t, d) in enumerate(STEPS))
    return f'''<section class="lsec sec-line">
  <div class="wrap">{head("Как воспользоваться акцией", f"Четыре простых шага от заявки до фиксации цены 260{NB}000{NB}₽ в договоре.")}</div>
  <ol class="lsteps lsteps--4 wrap">{items}</ol>
</section>'''


def doctors():
    import re
    html = B.doctors().replace(">Врачи<", ">Врачи, участвующие в акции<", 1)
    cards = re.findall(r'<article class="doc .*?</article>', html, flags=re.S)
    picked = [c for c in cards if "Еременко" in c or "Глебова" in c]
    if len(picked) < 2:
        picked = cards[:2]
    return f'''<section class="lsec sec-line">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Врачи, участвующие в акции</h2></div>
  <div class="docs wrap ldocs-grid">{"".join(picked[:2])}</div>
</section>'''


def cases():
    cards = "".join(f'''<article class="lcase">
      <div class="lcase__media">{C.compare(b, a, w, h, note)}</div>
      <div class="lcase__body">
        <h3 class="h4">{e(title)}</h3>
        <p class="b"><span class="muted">Врач:</span> <a href="{R["vrach"]}">{e(doc)}</a></p>
      </div>
    </article>''' for b, a, w, h, note, title, doc in CASES)
    return f'''<section class="lsec sec-line">
  <div class="wrap">{head("Кейсы", "Фотографии публикуются с письменного согласия пациента, без ретуши и без изменения ракурса между кадрами.")}</div>
  <div class="lcases wrap">{cards}</div>
  <div class="sec-btn wrap"><a class="btn btn--secondary" href="{R["keisy"]}">Смотреть все кейсы</a></div>
</section>'''


def terms():
    rows = "".join(f'<div class="lterm"><dt class="lt">{e(k)}</dt><dd>{v}</dd></div>' for k, v in TERMS)
    return f'''<section class="lsec sec-line">
  <div class="wrap">{head("Условия акции")}</div>
  <div class="wrap"><dl class="lterms">{rows}</dl><p class="lterms__note">Имеются противопоказания. Необходима консультация специалиста.</p></div>
</section>'''


def services():
    rows = "".join(f'''<li class="lsrv__row">
      <span class="h4 lsrv__name">{e(name)}</span>
      <span class="h4 lsrv__price">{price}</span>
      <a class="btn btn--secondary lsrv__btn" href="{href}">Подробнее</a>
    </li>''' for name, price, href in SERVICES)
    return f'''<section class="lsec sec-line">
  <div class="wrap">{head("Услуги, на которые действует акция")}</div>
  <div class="wrap"><ul class="lsrv">{rows}</ul></div>
</section>'''


def faq():
    items = "".join(f'''<details class="lfaq__item"{" open" if is_open else ""}>
      <summary class="lfaq__q"><span>{e(q)}</span><span class="lfaq__plus" aria-hidden="true"></span></summary>
      <p class="b muted lfaq__a">{e(a)}</p>
    </details>''' for q, a, is_open in FAQ)
    return f'''<section class="lsec sec-line">
  <div class="wrap">{head("Частые вопросы по акции")}</div>
  <div class="wrap"><div class="lfaq">{items}</div></div>
</section>'''


def cta():
    return B.cta().replace(">Записаться на консультацию<", ">Записаться на акцию<", 1)


def addresses():
    return B.addresses().replace(">Адреса клиник<", ">Где действует акция<", 1)


def other_promos():
    cards = "".join(f'''<article class="lother-card js-reveal" style="--i:{i}">
      <a class="lother-card__media" href="{href}"><img src="{img}" alt="{e(title)}" width="580" height="326" loading="lazy"></a>
      <div class="lother-card__body">
        <div class="lother-card__top">
          <span class="lother-card__date">{e(until)}</span>
          <h3 class="h4">{e(title)}</h3>
          <p class="b muted">{e(desc)}</p>
        </div>
        <a class="btn btn--secondary" href="{href}">Подробнее</a>
      </div>
    </article>''' for i, (img, title, desc, until, href) in enumerate(OTHER_PROMOS))
    return f'''<section class="lsec sec-line lother-sec">
  <div class="wrap">{head("Другие акции")}</div>
  <div class="lother wrap">{cards}</div>
</section>'''


def build():
    content = "\n".join([
        hero(), package(), steps(), doctors(), cases(),
        terms(), services(), faq(), cta(), addresses(), other_promos(),
    ])
    return f"{SLUG}.html", S.page(
        "Грудь «под ключ» — акция — ОН КЛИНИК", content,
        css=["css/cases.css", "css/lending.css"], js=["js/cases.js"],
        main_class="page--lend",
        desc="Акция «Грудь под ключ»: увеличение груди за 260 000 ₽ одной суммой, без доплат в процессе.",
        preload="/assets/img/akcii/p03.webp",
    )


if __name__ == "__main__":
    name, html = build()
    (Path(__file__).resolve().parent.parent.parent / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
