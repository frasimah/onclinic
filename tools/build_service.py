#!/usr/bin/env python3
"""Собирает biorevitalizaciya.html — страницу услуги «Биоревитализация».
Тексты — дословно из макета «Услуга / Биоревитализация — 1920» / «— 390». Общие блоки берутся из build.py."""
from pathlib import Path

import build as B
from routes import R
from build import ARR, NB, e, snav

ROOT = Path(__file__).resolve().parent.parent
IMG = "/assets/img/svc"
ICO = "/assets/icons/svc"

TOC = [
    ("chto", "Что это за процедура"),
    ("pokazaniya", "Показания"),
    ("zony", "Зоны применения"),
    ("kak", "Как проходит"),
    ("stoimost", "Стоимость услуг"),
    ("podgotovka", "Подготовка к процедуре"),
    ("rezultaty", "Результаты"),
    ("protivopokazaniya", "Противопоказания"),
]

LEAD = "Биоревитализация — введение препаратов на основе нативной гиалуроновой кислоты в поверхностные слои кожи. Гиалуроновая кислота удерживает воду и поддерживает работу собственных фибробластов, поэтому кожа восстанавливает плотность за счёт своих ресурсов, а не за счёт добавленного объёма. Черты лица при этом не меняются."

INDICATIONS = ["Сухость и обезвоженность кожи", "Потеря тонуса и упругости", "Мелкие мимические морщины",
               "Тусклый цвет лица и неровный рельеф", "Подготовка кожи к лазерным процедурам или пластической операции",
               "Восстановление кожи после активного солнца"]
ZONES = ["Лицо", "Вокруг глаз", "Шея", "Декольте", "Кисти рук"]
STEPS = [("1 ЭТАП", "Консультация", "Врач осматривает кожу, собирает анамнез и подбирает препарат под задачу"),
         ("2 ЭТАП", "Подготовка", "Очищение и аппликационная анестезия — 15–20 минут"),
         ("3 ЭТАП", "Процедура", "Папульная или линейная техника введения, 20–30 минут"),
         ("4 ЭТАП", "Рекомендации", "Уход на 3–5 дней и дата следующей процедуры курса")]
COURSE = [("3–4", "процедуры в курсе с интервалом 2–3 недели"), ("30–40", "минут занимает одна процедура"),
          ("2–3 дня", "держатся папулы в местах вкола"), ("до 6 мес.", "сохраняется эффект после курса")]
PRICES = [("Биоревитализация, 1 процедура", f"от 12{NB}000 ₽"), ("Курс из 3 процедур", f"от 33{NB}000 ₽"),
          ("Биоревитализация зоны вокруг глаз", f"от 9{NB}000 ₽"), ("Консультация врача-косметолога", "бесплатно")]
EQUIPMENT = [("eq1", "Камера кислородная O2one-H810", "Оксигенотерапия ускоряет рассасывание папул и улучшает микроциркуляцию — кожа восстанавливается быстрее."),
             ("eq2", "Аппарат R-SHOCK для ТЕКАР-терапии", "Снимает отёчность и дискомфорт после процедуры, сокращает срок реабилитации.")]
PROCEDURES = [("pr1", "Мезотерапия", f"от 8{NB}000 ₽"), ("pr2", "Ботулинотерапия", f"от 350 ₽ за{NB}единицу"),
              ("pr3", "Лазерная шлифовка", f"от 18{NB}000 ₽"), ("pr4", "Срединный пилинг", f"от 9{NB}500 ₽"),
              ("pr5", "Диагностика кожи", "бесплатно"), ("pr6", "Удаление образований", f"от 3{NB}500 ₽")]
PREP_INTRO = "Биоревитализация не требует госпитализации и анализов, но подготовка влияет на то, как пройдёт восстановление и как долго продержится результат курса."
PREP = ["Обсудить с врачом приём антикоагулянтов и добавок;", "За 3 дня исключить алкоголь;",
        "За сутки отказаться от бани, сауны и бассейна;", "Прийти на процедуру без макияжа;",
        "Не планировать процедуру за две недели до важного события."]
DIET = ["За 2 дня — отказ от алкоголя и препаратов, разжижающих кровь.", "В день процедуры — без спорта, бани и активного солнца.",
        "Первые 3 дня — без бассейна, сауны и агрессивного уход.", "Две недели — избегать солярия и прямого солнца без SPF."]
LIMITS = ["Нельзя проводить процедуру при обострении герпеса, воспалениях и повреждениях кожи в зоне обработки",
          "При повышенной температуре.", "В период приёма антикоагулянтов без согласования с врачом."]
RESULTS = ["Глубокое увлажнение и поддержание баланса влаги в коже;", "повышение тонуса и упругости тканей;",
           "выравнивание цвета лица;", "устранение морщин, признаков гравитационного птоза;",
           "рассасывание рубцов, осветление пигментации;", "подтягивающий эффект за счет ремоделирования естественного каркаса кожи."]
CASES = [("case1", "Инъекционная косметология · Контурная пластика", None),
         ("case2", "Фейслифтинг", "Пациентка 52 лет с провисанием кожи и выраженными носогубными складками. Проведен фейслифтинг средней и нижней зоны с липофилингом. Результат — естественный контур лица и заметное омоложение.")]
OPINION = "Биоревитализация — не про объём и не про изменение лица. Это работа с качеством кожи: мы возвращаем ей воду и даём фибробластам стимул работать. Поэтому результат виден не сразу, а к концу курса — и выглядит как хорошо отдохнувший человек, а не как проделанная процедура."
CONTRA = ["Беременность и период грудного вскармливания", "Аутоиммунные заболевания в активной фазе",
          "Воспаления и повреждения кожи в зоне обработки", "Нарушения свёртываемости крови",
          "Обострение хронических заболеваний и острые инфекции", "Онкологические заболевания в активной стадии"]
FAQ = ["Это больно?", "Когда виден результат?", "Сколько держится эффект?", "Можно ли делать процедуру летом?"]
MEDIA = ["Пятый канал", "Аргументы и факты", "Flacon", "Секрет фирмы", "MoskoNews", "Собеседник", "ProVezd"]

CHECK = f'<img class="ico-check" src="{ICO}/i-check.svg" alt="" width="16" height="11">'
INFO = f'<img class="ico-info" src="{ICO}/i-info.svg" alt="" width="28" height="28">'


def head(title, sid=None, extra="", line=True):
    return f'<div class="sec-head wrap"{f" id={sid!r}" if sid else ""}><h2 class="h2 js-reveal">{title}</h2>{extra}</div>'


def hero():
    promos = [("promo1", "Биоревитализация и мезотерапия", '<b>со скидкой 20%</b>'),
              ("promo2", "Приём косметолога", '<b>бесплатно</b> для первичных пациентов'),
              ("promo1", "Курс от 3 процедур", '<b>подарок</b> — диагностика кожи')]
    items = "".join(f'<a class="promo__item" href="{R["novost"]}"><img src="{IMG}/{p}.webp" alt="" width="80" height="100"><span>{e(a)}<br>{b}</span></a>' for p, a, b in promos)
    crumbs = " ".join(['<a href="/">главная</a>', '<span>-</span>', f'<a href="{R["uslugi"]}">услуги</a>', '<span>-</span>', f'<a href="{R["kosmetologiya"]}">косметология</a>', '<span>-</span>', '<span aria-current="page">биоревитализация</span>'])
    return f'''<nav class="crumbs-m" aria-label="Хлебные крошки"><a href="/">главная</a> / <a href="{R['uslugi']}">услуги</a> / <a href="{R['kosmetologiya']}">косметология</a> / <span>биоревитализация</span></nav>
<div class="hero-band">
<section class="hero hero--svc" id="top">
  <div class="hero__media js-parallax">
    <picture>
      <source media="(min-width: 768px)" srcset="{IMG}/hero-1440.webp 1440w, {IMG}/hero.webp 2400w" sizes="100vw">
      <img src="{IMG}/hero-m.webp" alt="" width="2400" height="1300" fetchpriority="high">
    </picture>
  </div>
  <div class="hero__shade"></div>
  <div class="hero__inner wrap">
    <div class="hero__text">
      <nav class="crumbs rise" style="--i:0" aria-label="Хлебные крошки">{crumbs}</nav>
      <h1 class="h1 hero__title"><span class="ln"><span style="--i:1">Биоревитализация</span></span></h1>
      <p class="bl hero__sub rise" style="--i:2">Инъекции гиалуроновой кислоты возвращают коже влагу изнутри: работают с плотностью, тонусом и мелкими морщинами, не меняя черты лица</p>
      <a class="btn btn--primary hero__cta rise" style="--i:3" href="#zapis"><span class="t-d">Записаться на консультацию</span><span class="t-m">Записаться на бесплатную консультацию</span></a>
    </div>
  </div>
</section>
<div class="promo rise js-carousel" style="--i:5">
  <div class="promo__head"><h2 class="h4">Акции</h2>{snav("Акции")}</div>
  <div class="promo__list track js-track">{items}</div>
</div>
</div>'''


def intro():
    toc = "".join(f'<li><a class="js-toc{" is-on" if i == 0 else ""}" href="#{sid}" data-toc="{sid}">{e(t)}</a></li>' for i, (sid, t) in enumerate(TOC))
    return f'''<section class="intro sec-line js-spy" id="chto">
  <nav class="intro__toc" aria-label="Содержание страницы"><ul>{toc}</ul></nav>
  <h2 class="h2 intro__title-m">Что это за процедура</h2>
  <p class="h3 intro__lead js-reveal">{e(LEAD)}</p>
</section>'''


def indications():
    items = "".join(f'<li class="h4 js-reveal" style="--i:{i}">{e(t)}</li>' for i, t in enumerate(INDICATIONS))
    return f'''<section class="sec-line js-spy" id="pokazaniya">{head("Показания")}
  <ul class="ind wrap">{items}</ul>
</section>'''


def zones():
    cards = "".join(f'''<figure class="zone">
      <div class="zone__photo"><img src="{IMG}/zone{i + 1}.webp" alt="" loading="lazy" width="336" height="480"></div>
      <figcaption class="h4">{e(z)}</figcaption>
    </figure>''' for i, z in enumerate(ZONES))
    return f'''<section class="sec-line js-spy" id="zony">{head("Зоны применения")}
  <div class="zones track js-dots-src" data-dots-src="zones">{cards}</div>
  <div class="dots dots--zones js-dots" data-dots="zones"></div>
</section>'''


def steps():
    items = "".join(f'''<li class="step js-reveal" style="--i:{i}">
      <span class="bl muted step__n">{e(n)}</span>
      <div class="step__body"><h3 class="h4">{e(t)}</h3><p class="b muted">{e(d)}</p></div>
    </li>''' for i, (n, t, d) in enumerate(STEPS))
    return f'''<section class="sec-line js-spy" id="kak">{head("Как проходит")}
  <ol class="steps track">{items}</ol>
</section>'''


def course():
    items = "".join(f'''<div class="course__item js-reveal" style="--i:{i % 2}">
      <span class="course__num">{e(n)}</span><p class="bl">{e(t)}</p>
    </div>''' for i, (n, t) in enumerate(COURSE))
    return f'''<section class="sec-line">{head("Что даёт курс")}
  <div class="course wrap">{items}</div>
</section>'''


def prices():
    items = "".join(f'<div class="price__item"><h3 class="h4">{e(n)}</h3><p class="h3">{p}</p></div>' for n, p in PRICES)
    return f'''<section class="sec-line js-spy" id="stoimost">{head("Стоимость услуг")}
  <div class="price wrap">{items}</div>
</section>'''


def equipment():
    cards = "".join(f'''<article class="dir eq">
      <div class="dir__photo"><picture><source media="(max-width: 767px)" srcset="{IMG}/{img}-m.webp"><img src="{IMG}/{img}.webp" alt="" loading="lazy" width="300" height="400"></picture></div>
      <div class="dir__body">
        <div class="dir__text"><h3 class="h3">{e(t)}</h3><p class="b clamp2">{e(d)}</p></div>
        <a class="btn btn--secondary dir__btn" href="{R['apparat']}">Подробнее</a>
      </div>
    </article>''' for img, t, d in EQUIPMENT)
    title = f'<div class="sec-head__text"><h2 class="h2 js-reveal">Чем поддерживаем результат</h2><p class="b">Курс биоревитализации усиливают аппаратные методики — они ускоряют восстановление после инъекций и продлевают эффект.</p></div>'
    return f'''<section class="sec-line js-carousel">
  <div class="sec-head wrap">{title}{snav("Чем поддерживаем результат")}</div>
  <div class="track eqs js-track">{cards}</div>
</section>'''


def procedures():
    cards = "".join(f'''<article class="proc">
      <div class="proc__photo"><img src="{IMG}/{img}.webp" alt="" loading="lazy" width="580" height="828"></div>
      <div class="proc__body"><h3 class="h4">{e(t)}</h3><p class="lbl">{p}</p><a class="btn btn--secondary" href="{R['uslugi']}">Подробнее</a></div>
    </article>''' for img, t, p in PROCEDURES)
    return f'''<section class="sec-line">{head("Другие процедуры направления")}
  <div class="procs track">{cards}</div>
</section>'''


def preparation():
    items = []
    for i, t in enumerate(PREP):
        note = f'<p class="prep__note b">{INFO}Папулы держатся 2–3 дня</p>' if i == len(PREP) - 1 else ""
        items.append(f'<li><span class="prep__n">{i + 1:02d}</span><div><p>{e(t)}</p>{note}</div></li>')
    diet = "".join(f'<li class="js-reveal" style="--i:{i}">{CHECK}<p class="b">{e(t)}</p></li>' for i, t in enumerate(DIET))
    limits = "".join(f'<li class="js-reveal" style="--i:{i}"><span class="h4">({i + 1:02d})</span><p class="h4">{e(t)}</p></li>' for i, t in enumerate(LIMITS))
    return f'''<section class="sec-line prep-sec js-spy" id="podgotovka">
  <div class="prep wrap">
    <div class="prep__head"><h2 class="h2 js-reveal">Подготовка<br>к процедуре</h2><p class="b">{e(PREP_INTRO)}</p></div>
    <div class="prep__main"><p class="bl">Что сделать заранее:</p><ol class="prep__list">{"".join(items)}</ol></div>
  </div>
  <div class="wrap sub-block"><p class="bl">Диета и образ жизни:</p><ul class="diet">{diet}</ul></div>
  <div class="wrap sub-block"><p class="bl">Важные ограничения:</p><ul class="limits">{limits}</ul></div>
</section>'''


def results():
    items = "".join(f'<li>{CHECK}<span class="bl">{e(t)}</span></li>' for t in RESULTS)
    return f'''<section class="results sec-line js-spy" id="rezultaty">
  <div class="results__photo js-reveal js-reveal--fade"><picture><source media="(max-width: 767px)" srcset="{IMG}/result-m.webp"><img src="{IMG}/result.webp" alt="" loading="lazy" width="945" height="1060"></picture></div>
  <div class="results__body">
    <h2 class="h2 js-reveal">Результаты</h2>
    <p class="h3">Результат заметен практически сразу и сохраняется до 6–10 месяцев.</p>
    <p class="bl">Обычно пациенты отмечают следующие изменения:</p>
    <ul class="results__list">{items}</ul>
  </div>
</section>'''


def cases():
    from build import KNOB
    items = []
    for img, title, text in CASES:
        desc = f'<p class="b">{e(text)}</p>' if text else ""
        items.append(f'''<article class="case">
      <div class="cmp js-compare" tabindex="0" role="slider" aria-label="Сравнение: до и после" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50">
        <img src="{IMG}/{img}-after.webp" alt="После" loading="lazy">
        <img class="cmp__before" src="{IMG}/{img}-before.webp" alt="До" loading="lazy">
        <span class="cmp__line"></span><span class="cmp__knob">{KNOB}</span>
      </div>
      <div class="case__body">
        <h3 class="h4">{e(title)}</h3>
        {desc}
        <div class="case__doc b"><span>Врач:</span><span>—</span></div>
      </div>
    </article>''')
    return f'''<section class="sec-line js-carousel">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Примеры работ</h2>{snav("Примеры работ")}</div>
  <div class="track cases js-track">{"".join(items)}</div>
  <div class="sec-btn wrap"><a class="btn btn--secondary" href="{R['keisy']}">Показать все кейсы</a></div>
</section>'''


def opinion():
    return f'''<section class="opinion sec-line">
  <h2 class="h2 js-reveal">Мнение врача</h2>
  <blockquote class="h3 opinion__text js-reveal">{e(OPINION)}</blockquote>
  <figure class="opinion__doc js-reveal">
    <img src="{IMG}/opinion.webp" alt="Братилова Анастасия Викторовна" loading="lazy" width="160" height="232">
    <figcaption><span class="bl">Братилова Анастасия Викторовна</span><span class="b">Ведущий дерматовенеролог, косметолог, трихолог</span></figcaption>
  </figure>
</section>'''


def contra():
    items = "".join(f'<li class="h4">{e(t)}</li>' for t in CONTRA)
    return f'''<section class="sec-line js-spy js-carousel" id="protivopokazaniya">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Противопоказания</h2>{snav("Противопоказания")}</div>
  <ul class="contra track js-track">{items}</ul>
  <div class="wrap"><p class="notice b">{INFO}Окончательный список противопоказаний определяет врач на очной консультации.</p></div>
</section>'''


def why():
    return B.stats().replace('<section class="sec-line">', f'<section class="sec-line why">{head("Почему выбирают нас")}', 1)


def faq():
    plus = f'<img src="{ICO}/i-plus.svg" alt="" width="20" height="20">'
    items = "".join(
        f'''<li class="faq__item js-faq-item">
      <button class="faq__head js-faq-toggle" type="button" aria-expanded="false"><span class="h4">{e(q)}</span>{plus}</button>
      <div class="faq__ans"><div class="faq__ans-in"><p class="b muted">{e(B.faq_answer(q))}</p></div></div>
    </li>''' for q in FAQ
    )
    return f'''<section class="sec-line">{head("Вопрос-ответ")}
  <div class="wrap"><ul class="faq">{items}</ul>
  <a class="btn btn--secondary faq__ask" href="#zapis"><img src="{ICO}/i-pen.svg" alt="" width="20" height="20">Задать вопрос</a></div>
</section>'''


def media():
    logos = "".join(f'<li><img src="{ICO}/media{i + 1}.svg" alt="{e(n)}" loading="lazy"></li>' for i, n in enumerate(MEDIA))
    return f'''<section class="sec-line media-sec">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">О нас пишут</h2><a class="btn btn--secondary" href="{R['smi']}">Читать статьи</a></div>
  <div class="wrap"><ul class="media">{logos}</ul></div>
</section>'''


def island():
    items = "".join(f'<li><a class="js-toc" href="#{sid}" data-toc="{sid}">{e(t)}</a></li>' for sid, t in TOC)
    return f'''<div class="island js-island">
  <ul class="island__list" id="island-list">{items}</ul>
  <button class="island__btn" type="button" aria-expanded="false" aria-controls="island-list">
    <span class="island__cur js-island-cur">{e(TOC[0][1])}</span><span class="island__n js-island-n">{f"1/{len(TOC)}"}</span>{B.CHEV}
  </button>
</div>'''


def page():
    import layout as S
    body = "\n".join([
        B.header(), '<main class="page page--svc">', hero(), intro(), indications(), zones(), steps(), course(), prices(),
        equipment(), procedures(), preparation(), results(), cases(), opinion(), contra(), B.doctors(), why(), B.awards(),
        faq(), media(), B.cta(), B.reviews(), B.addresses(), "</main>", B.footer(), island()])
    return S.doc("Биоревитализация — ОН КЛИНИК", body, css=["service.css"], body_class="svc",
                 desc="Тестовая страница услуги ОН КЛИНИК: биоревитализация.",
                 preload=(f"{IMG}/hero-1440.webp 1440w, {IMG}/hero.webp 2400w", "100vw"))


if __name__ == "__main__":
    html = page()
    (ROOT / "biorevitalizaciya.html").write_text(html, encoding="utf-8")
    print("biorevitalizaciya.html", len(html) // 1024, "KB")
