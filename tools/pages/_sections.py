"""Общие блоки группы «sections»: страницы «Услуги», «Раздел / Пластическая хирургия», «Раздел / Косметология».

Классы кита — из styles.css; первый экран, акции, оглавление, островок, «Этапы», FAQ, «О нас пишут» — классы service.css
(подключается вторым файлом). Свои классы группы — с префиксом sx- в css/sections.css.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build as B  # noqa: E402
from build import ARR, CHEV, KNOB, NB, e, snav  # noqa: E402,F401
from routes import R  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
CSS = ["service.css", "css/sections.css"]
SVC_ICO = "/assets/icons/svc"


def write(name, html):
    (ROOT / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")


def rule():
    """Тонкая линия-разделитель между секциями (десктоп; на телефоне линии дают .sec-line)."""
    return '<div class="sx-rule wrap" aria-hidden="true"></div>'


def head(title, lead=None, nav=None, h="h2"):
    lead_html = f'<p class="bl muted">{lead}</p>' if lead else ""
    nav_html = snav(title, nav) if nav else ""
    return f'''<div class="sec-head wrap sx-head"><div class="sx-head__text"><h2 class="{h}" data-reveal>{title}</h2>{lead_html}</div>{nav_html}</div>'''


# ---------- первый экран раздела ----------
def hero(slug, mod, crumb, title, sub_d, sub_m, cta_d, cta_m, promos, big_w=2400, big_h=1340):
    """promos: [(картинка, строка 1, html второй строки)]. Разметка — как у страницы услуги (hero--svc)."""
    img = f"/assets/img/{slug}"
    items = "".join(f'<a class="promo__item" href="{R["biorevitalizaciya"] if a.startswith("Биоревитализация") else R["novost"]}"><img src="{img}/{p}.webp" alt="" width="80" height="100"><span>{e(a)}<br>{b}</span></a>' for p, a, b in promos)
    items_m = "".join(f'<a class="promo-m__item" href="{R["biorevitalizaciya"] if a.startswith("Биоревитализация") else R["novost"]}"><img src="{img}/{p}.webp" alt="" width="64" height="80"><span>{e(a)}<br>{b}</span></a>' for p, a, b in promos)
    crumbs = " ".join(['<a href="/">главная</a>', '<span>-</span>', f'<a href="{R["uslugi"]}">услуги</a>', '<span>-</span>', f'<span aria-current="page">{e(crumb)}</span>'])
    sub = f'<span class="t-d">{e(sub_d)}</span><span class="t-m">{e(sub_m)}</span>' if sub_m != sub_d else e(sub_d)
    cta = f'<span class="t-d">{e(cta_d)}</span><span class="t-m">{e(cta_m)}</span>' if cta_m != cta_d else e(cta_d)
    return f'''<nav class="crumbs-m" aria-label="Хлебные крошки"><a href="/">главная</a> / <a href="{R["uslugi"]}">услуги</a> / <span>{e(crumb)}</span></nav>
<section class="hero hero--svc hero--{mod}" id="top">
  <div class="hero__media" data-parallax>
    <picture>
      <source media="(max-width: 767px)" srcset="{img}/hero-m.webp">
      <img src="{img}/hero.webp" srcset="{img}/hero-1440.webp 1440w, {img}/hero.webp {big_w}w" sizes="100vw" alt="" width="{big_w}" height="{big_h}" fetchpriority="high">
    </picture>
  </div>
  <div class="hero__shade"></div>
  <div class="hero__inner wrap">
    <div class="hero__text">
      <nav class="crumbs rise" style="--i:0" aria-label="Хлебные крошки">{crumbs}</nav>
      <h1 class="h1 hero__title"><span class="ln"><span style="--i:1">{e(title)}</span></span></h1>
      <p class="bl hero__sub rise" style="--i:2">{sub}</p>
      <a class="btn btn--primary hero__cta rise" style="--i:3" href="#zapis">{cta}</a>
    </div>
    <div class="promo rise" style="--i:5">
      <div class="promo__head"><h2 class="h4">Акции</h2><div class="promo__nav"><button type="button" aria-label="Назад">←</button><span>1/3</span><button type="button" aria-label="Вперёд">→</button></div></div>
      <div class="promo__list">{items}</div>
    </div>
  </div>
</section>
<section class="promo-m" hidden>
  <div class="promo-m__head"><h2 class="h4">Акции</h2><span class="b">←{NB}{NB}1/3{NB}{NB}→</span></div>
  <div class="promo-m__list">{items_m}</div>
</section>'''


def intro(toc, lead, paras, mod):
    """Оглавление (подсветка раздела и островок — app.js) + лид и описание."""
    links = "".join(f'<li><a href="#{sid}" data-toc="{sid}"{" class=is-on" if i == 0 else ""}>{e(t)}</a></li>' for i, (sid, t) in enumerate(toc))
    text = "".join(f"<p>{e(p)}</p>" for p in paras)
    return f'''<section class="intro sx-intro sx-intro--{mod}">
  <nav class="intro__toc" aria-label="Содержание страницы"><ul>{links}</ul></nav>
  <div class="sx-intro__body">
    <p class="h3 sx-intro__lead" data-reveal>{e(lead)}</p>
    <div class="bl sx-intro__text">{text}</div>
  </div>
</section>'''


def island(toc):
    items = "".join(f'<li><a href="#{sid}" data-toc="{sid}">{e(t)}</a></li>' for sid, t in toc)
    return f'''<div class="island" data-island>
  <ul class="island__list" id="island-list">{items}</ul>
  <button class="island__btn" type="button" aria-expanded="false" aria-controls="island-list">
    <span class="island__cur" data-island-cur>{e(toc[0][1])}</span><span class="island__n" data-island-n>1/{len(toc)}</span>{CHEV}
  </button>
</div>'''


# ---------- общие блоки Главной в вариантах макетов разделов ----------
def why(sid=None):
    """«Почему выбирают нас»: заголовок + блок 17 / 50+ / 30 с Главной. sid — если раздел есть в оглавлении."""
    spy = f' id="{sid}" data-spy' if sid else ""
    return B.stats().replace('<section class="sec-line">', f'<section class="sec-line sx-why"{spy}>{head("Почему выбирают нас")}', 1)


def awards_row():
    """Три награды с Главной; на десктопе макета раздела — без кнопок «Подробнее» и «Все награды»."""
    return B.awards().replace('<section class="sec-line">', '<section class="sec-line sx-awards">', 1)


def doctors(title, sid):
    html = B.doctors().replace('<section class="sec-line" id="vrachi" data-carousel>', f'<section class="sec-line sx-docs" id="{sid}" data-spy data-carousel>', 1)
    if title != "Врачи":
        html = html.replace('data-reveal>Врачи</h2>', f'data-reveal>{e(title)}</h2>', 1).replace('aria-label="Врачи:', f'aria-label="{e(title)}:')
    return html


def cases(items, sid="keisy", lead=None):
    """items: [(путь до/после без суффикса, заголовок, текст или None, врач или None)]."""
    cards = []
    for src, title, text, doc in items:
        desc = f'<p class="b">{e(text)}</p>' if text else ""
        who = f'<a class="link" href="{R["vrach"]}">{e(doc)} {ARR}</a>' if doc else "<span>—</span>"
        cards.append(f'''<article class="case">
      <div class="cmp" data-compare tabindex="0" role="slider" aria-label="Сравнение: до и после" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50">
        <img src="{src}-after.webp" alt="После" loading="lazy">
        <img class="cmp__before" src="{src}-before.webp" alt="До" loading="lazy">
        <span class="cmp__tag cmp__tag--b">до</span><span class="cmp__tag cmp__tag--a">после</span>
        <span class="cmp__line"></span><span class="cmp__knob">{KNOB}</span>
      </div>
      <div class="case__body">
        <h3 class="h4"><a class="sx-case-link" href="{R["keis"]}">{e(title)}</a></h3>
        {desc}
        <div class="case__doc b"><span>Врач:</span>{who}</div>
      </div>
    </article>''')
    lead_html = f'<p class="b muted">{e(lead)}</p>' if lead else ""
    return f'''<section class="sec-line sx-cases" id="{sid}" data-spy data-carousel>
  <div class="sec-head wrap sx-head"><div class="sx-head__text"><h2 class="h2" data-reveal>Кейсы</h2>{lead_html}</div>{snav("Кейсы")}</div>
  <div class="track cases" data-track>{"".join(cards)}</div>
  <div class="sec-btn wrap"><a class="btn btn--secondary" href="{R["keisy"]}">Показать все кейсы</a></div>
</section>'''


# отзывы — полные тексты из макетов разделов (на Главной текст обрезан многоточием)
def reviews():
    """Отзывы — общий блок Главной: правка клиента №5 («Правки клиента · 16.10.2026»)."""
    return B.reviews()


def faq(questions, sid="faq"):
    """Вопрос-ответ: в макетах только вопросы, ответов нет — без раскрытия (как на странице услуги)."""
    plus = f'<img src="{SVC_ICO}/i-plus.svg" alt="" width="20" height="20">'
    items = "".join(f'<li class="faq__q"><span class="h4">{e(q)}</span>{plus}</li>' for q in questions)
    return f'''<section class="sec-line sx-faq" id="{sid}" data-spy>{head("Вопрос-ответ")}
  <div class="wrap"><ul class="faq">{items}</ul>
  <a class="btn btn--secondary faq__ask" href="#zapis"><img src="{SVC_ICO}/i-pen.svg" alt="" width="20" height="20">Задать вопрос</a></div>
</section>'''


def media():
    names = ["Пятый канал", "Аргументы и факты", "Flacon", "Секрет фирмы", "MoskoNews", "Собеседник", "ProVezd"]
    logos = "".join(f'<li><img src="{SVC_ICO}/media{i + 1}.svg" alt="{e(n)}" loading="lazy"></li>' for i, n in enumerate(names))
    return f'''<section class="sec-line media-sec sx-media">
  <div class="sec-head wrap"><h2 class="h2" data-reveal>О нас пишут</h2><a class="btn btn--secondary" href="{R["smi"]}">Читать статьи</a></div>
  <div class="wrap"><ul class="media track">{logos}</ul></div>
</section>'''


def steps(items):
    lis = "".join(f'''<li class="step" data-reveal style="--i:{i}">
      <span class="bl step__n">{e(n)}</span>
      <div class="step__body"><h3 class="h4">{e(t)}</h3><p class="b muted">{e(d)}</p></div>
    </li>''' for i, (n, t, d) in enumerate(items))
    return f'<ol class="steps steps--6 track">{lis}</ol>'
