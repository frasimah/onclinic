#!/usr/bin/env python3
"""Акция / Новость — детальная: макеты «… — 1920» и «… — 390 (mobile)». Собрать: python3 tools/pages/novost.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import _news as N  # noqa: E402
import build as B  # noqa: E402
import layout as S  # noqa: E402
from build import e  # noqa: E402
from routes import R  # noqa: E402

SLUG = "novost"
TITLE = [("Новая акция поможет воплотить вашу мечту: грудь «под ключ» за ", False), ("260\u00a0000\u00a0₽", True)]
LABEL = "АКЦИЯ  ·  14 июля 2026"
LEAD = "Акция проходит в клиниках на Таганской и Новом Арбате с 8 по 30 июня 2026 года."
TEXT = [
    ("Что входит в пакет",
     "Бесплатная консультация пластического хирурга. Базовое обследование: анализы крови — общий, биохимический, на гепатиты, сифилис и ВИЧ, коагулограмма. Приёмы терапевта и анестезиолога. Сама операция и пребывание в стационаре. Осмотр после операции.\n\nПредоперационное обследование, консультации других специалистов и прочие услуги оплачиваются отдельно."),
    ("Как воспользоваться",
     "Записаться на бесплатную консультацию хирурга и сообщить об акции при записи. На консультации врач подтверждает участие и фиксирует цену — доплат сверх пакета нет. Дальше назначается дата операции.\n\nУ хирургов Еременко В. С. и Глебовой Ю. Б. действует скидка 25%, у остальных — 50%. Хирург Майский И. А. в акции не участвует."),
]
TERMS = [("Срок", "с 8 по 30 июня 2026 года", False), ("Клиники", "Таганская, Новый Арбат", False),
         ("Скидка", "до 50%", True), ("Цена по акции", "260 000 ₽", True), ("Что нужно", "сообщить об акции при записи", False)]
SERVICES = [("Маммопластика (пластика груди)", "от 83 650 ₽"), ("Увеличение груди", "от 110 270 ₽"),
            ("Мастопексия (подтяжка груди)", "по запросу"), ("Коррекция формы ареолы", "по запросу")]
OTHER = [  # фото — те же, что у этих акций в списке акций
    ("p03", "Маммопластика со скидкой 50%",
     [("Увеличение, уменьшение или подтяжка груди ", False), ("со скидкой 50%", True), (" до 30 сентября.", False)]),
    ("p04", "Блефаропластика", [("Омоложение глаз — ", False), ("от 63 250 ₽", True), (" вместо 126 500 ₽.", False)]),
    ("p19", "Омоложение Heleo 4", [("«Всё лицо» — ", False), ("7 480 ₽", True), (", «лицо + шея» — ", False), ("9 090 ₽", True), (". Без реабилитации.", False)]),
]
OTHER_DATE = "до 30 сентября 2026"


def head():
    plain = "".join(t for t, _ in TITLE)
    html = S.phead(plain, [("акции", R["akcii"]), ("грудь «под ключ»", None)])
    html = html.replace(f">{e(plain)}</h1>", f'>{N.rich(TITLE)}</h1>\n  <p class="nw-hero-disc">Скидка до 50% — 260\u00a0000\u00a0₽</p>')
    return html.replace('<h1 class="h1 phead__title"', f'<p class="nw-label">{e(LABEL)}</p>\n  <h1 class="h1 phead__title"', 1)


def cover():
    return f'''<figure class="nw-cover wrap js-reveal js-reveal--fade"><picture>
  <source media="(min-width: 768px)" srcset="/assets/img/{SLUG}/cover-1200.webp 1200w, /assets/img/{SLUG}/cover.webp 2400w" sizes="(max-width: 1919px) 100vw, 1800px">
  <img src="/assets/img/{SLUG}/cover-1200.webp" alt="" width="1800" height="1013" fetchpriority="high">
</picture></figure>'''


def article():
    text = "".join(f'<h2 class="h4">{e(h)}</h2><div class="bl nw-art__p">{N.paras(p)}</div>' for h, p in TEXT)
    rows = "".join(f'<div class="nw-terms__row"><dt>{e(k)}</dt><dd class="h4{" nw-red" if red else ""}">{e(v)}</dd></div>' for k, v, red in TERMS)
    return f'''<section class="nw-art wrap">
  <div class="nw-art__text js-reveal"><p class="bl nw-art__lead">{e(LEAD)}</p>{text}</div>
  <aside class="nw-terms js-reveal" style="--i:1">
    <h2 class="h4">Условия</h2>
    <dl class="nw-terms__list">{rows}</dl>
    <a class="btn btn--primary nw-terms__btn" href="#zapis">Записаться по акции</a>
    <p class="nw-terms__note">Имеются противопоказания. Необходима консультация специалиста.</p>
  </aside>
</section>'''


def services():
    rows = "".join(f'''<li class="nw-svc__row js-reveal" style="--i:{i}">
      <span class="nw-svc__name">{e(n)}</span>{f'<span class="nw-svc__price">{e(p)}</span>' if p else ""}<a class="btn btn--secondary nw-svc__link" href="{R["plastika"]}">Подробнее</a>
    </li>''' for i, (n, p) in enumerate(SERVICES))
    return f'''<section class="nw-svc sec-line">
  <div class="wrap"><h2 class="h3 js-reveal">Услуги, на которые действует акция</h2><ul class="nw-svc__list">{rows}</ul></div>
</section>'''


def doctors():
    arts = re.findall(r'<article class="doc\b.*?</article>', B.doctors(), re.S)
    title = "Врачи, участвующие в акции"
    return f'''<section class="sec-line nw-docs">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">{title}</h2></div>
  <div class="docs wrap">{arts[0]}{arts[5]}</div>
  <div class="nw-more nw-more--m wrap"><a class="btn btn--secondary" href="{R['vrachi']}">Все врачи</a></div>
</section>'''


def where():
    return B.addresses().replace(">Адреса клиник</h2>", ">Где действует акция</h2>", 1).replace(
        '<section class="addr sec-line js-map-root"', '<section class="addr sec-line nw-where js-map-root"', 1)


def other():
    cards = "".join(f'''<article class="nw-oc{" nw-oc--extra" if i >= 2 else ""}">
      <a class="nw-oc__photo" href="{R['novost']}" tabindex="-1" aria-hidden="true"><img src="/assets/img/akcii/{img}-600.webp" srcset="/assets/img/akcii/{img}-600.webp 600w, /assets/img/akcii/{img}.webp 1160w" sizes="(max-width: 767px) 300px, (max-width: 1199px) 50vw, 580px" alt="" loading="lazy" width="580" height="326"></a>
      <div class="nw-oc__body">
        <h3 class="nw-oc__title"><a href="{R['novost']}">{e(t)}</a></h3>
        <p class="nw-oc__lead">{N.rich(lead)}</p>
        <p class="nw-oc__date">{e(OTHER_DATE)}</p>
        <a class="btn btn--secondary nw-oc__link" href="{R['novost']}">Подробнее</a>
      </div>
    </article>''' for i, (img, t, lead) in enumerate(OTHER))
    return f'''<section class="sec-line nw-other">
  <div class="sec-head wrap"><h2 class="nw-other__h js-reveal">Другие акции</h2></div>
  <div class="nw-other__grid">{cards}</div>
  <div class="nw-more nw-more--m wrap"><button class="btn btn--secondary js-nw-more" type="button">Показать ещё</button></div>
</section>'''


def build():
    content = "\n".join([head(), cover(), article(), services(), doctors(), where(), other()])
    return f"{SLUG}.html", S.page("Грудь «под ключ» за 260 000 ₽ — ОН КЛИНИК", content, css=N.CSS, js=["js/news.js"], main_class="nw nw--novost",
                                  desc="Акция ОН КЛИНИК: грудь «под ключ» за 260 000 ₽.",
                                  preload=(f"/assets/img/{SLUG}/cover-1200.webp 1200w, /assets/img/{SLUG}/cover.webp 2400w", "(max-width: 1919px) 100vw, 1800px"))


if __name__ == "__main__":
    N.save(build)
