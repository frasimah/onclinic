"""Общие блоки страниц операций («Блефаропластика», «Ринопластика»).

Страница собирает список блоков из своих данных: O.hero(P), O.intro(P), O.figure(...), O.problems(...)…
Разметка и классы — как у страницы услуги (tools/build_service.py + service.css), свои — с префиксом op-
в css/operation.css. Общие блоки Главной (врачи, отзывы, запись, карта, награды) берутся из build.py.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build as B  # noqa: E402
import layout as S  # noqa: E402
from build import ARR, KNOB, NB, e, snav  # noqa: E402
from routes import R  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
CSS = ["service.css", "css/operation.css"]

# ид разделов оглавления (порядок ссылок — как в макете)
TOC_IDS = ["ob-usluge", "oblast", "cel", "metodiki", "protivopokazaniya", "statistika"]

MEDIA = ["Пятый канал", "Аргументы и факты", "Flacon", "Секрет фирмы", "MoskoNews", "Собеседник", "ProVezd"]
SVC_ICO = "/assets/icons/svc"


def money(text):
    """Неразрывные пробелы в суммах: «126 500 ₽», «1 046 400 руб.» не разрываются переносом."""
    text = re.sub(r"(?<=\d) (?=\d{3}\b)", NB, text)
    return re.sub(r" (?=₽|руб)", NB, text)


def img(slug, name):
    return f"/assets/img/{slug}/{name}.webp"


def ico(slug, name, w, h, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="/assets/icons/{slug}/{name}.svg" alt="" width="{w}" height="{h}">'


def lines(text):
    """Перенос строки из макета (\\n) → <br>."""
    return '<br class="op-br">'.join(e(x.strip()) for x in text.split("\n"))


def head(title, sub=None, extra="", sid=None, cls=""):
    """Заголовок секции: H2 (+ подзаголовок) и, при необходимости, стрелки карусели справа."""
    sid_attr = f' id="{sid}"' if sid else ""
    t = f'<h2 class="h2 js-reveal">{lines(title)}</h2>'
    if sub:
        t = f'<div class="op-head__text">{t}<p class="bl muted">{e(sub)}</p></div>'
    return f'<div class="sec-head wrap{(" " + cls) if cls else ""}"{sid_attr}>{t}{extra}</div>'


def more_btn(label, href="#", cls="btn btn--secondary"):
    if href is None:
        return f'<button class="{cls}" type="button">{e(label)}</button>'
    return f'<a class="{cls}" href="{href}">{e(label)}</a>'


# ---------- первый экран ----------
def hero(P):
    s = P["slug"]
    trail = [("пластическая хирургия", R["plastika"]), ("пластика лица", "#"), (P["crumb"], None)]
    parts = ['<a href="/">главная</a>']
    for label, link in trail:
        parts.append("<span>-</span>")
        parts.append(f'<a href="{link}">{e(label)}</a>' if link else f'<span aria-current="page">{e(label)}</span>')
    parts_m = ['<a href="/">главная</a>'] + [
        f'<a href="{link}">{e(label)}</a>' if link else f'<span aria-current="page">{e(label)}</span>' for label, link in trail]
    title = "".join(f'<span class="ln"><span style="--i:{i + 1}">{e(t)}</span></span>' for i, t in enumerate(P["h1"]))
    promo = []
    for i, (name, red, rest) in enumerate(P["promos"], 1):
        img_name = f"promo{((i - 1) % 2) + 1}"
        promo.append((img_name, f'{e(name)}<br><b>{e(money(red))}</b>{e(money(rest))}'))
    items = "".join(f'<a class="promo__item" href="{R["novost"]}"><img src="{img(s, p)}" alt="" width="80" height="100"><span>{t}</span></a>' for p, t in promo)
    return f'''<nav class="crumbs-m" aria-label="Хлебные крошки">{" / ".join(parts_m)}</nav>
<div class="hero-band hero-band--op">
<section class="hero hero--svc hero--op" id="top">
  <div class="hero__media">
    <picture>
      <source media="(min-width: 768px)" srcset="{img(s, "hero-1024")} 1024w, {img(s, "hero")} 1920w" sizes="(max-width: 1920px) 100vw, 1920px">
      <img src="{img(s, "hero-m")}" alt="" width="1920" height="1040" fetchpriority="high">
    </picture>
  </div>
  <div class="hero__shade"></div>
  <div class="hero__inner wrap">
    <div class="hero__text">
      <nav class="crumbs rise" style="--i:0" aria-label="Хлебные крошки">{" ".join(parts)}</nav>
      <h1 class="h1 hero__title">{title}</h1>
      <p class="bl hero__sub rise" style="--i:2">{e(P["sub"])}</p>
      <a class="btn btn--primary hero__cta rise" style="--i:3" href="#zapis">Записаться на бесплатную консультацию</a>
    </div>
  </div>
</section>
<div class="promo rise js-carousel" style="--i:5">
  <div class="promo__head"><h2 class="h4">Акции</h2>{snav("Акции")}</div>
  <div class="promo__list track js-track">{items}</div>
</div>
</div>'''


# ---------- оглавление и лид ----------
def intro(P):
    toc = "".join(f'<li><a class="js-toc{" is-on" if i == 0 else ""}" href="#{sid}" data-toc="{sid}">{e(t)}</a></li>'
                  for i, (sid, t) in enumerate(zip(TOC_IDS, P["toc"])))
    return f'''<section class="intro op-intro sec-line js-spy" id="ob-usluge">
  <nav class="intro__toc" aria-label="Содержание страницы"><ul>{toc}</ul></nav>
  <p class="h3 intro__lead js-reveal">{e(P["lead"])}</p>
</section>'''


def island(P):
    """Список островка — в порядке разделов на странице, чтобы совпадал счётчик «n/6»."""
    pairs = dict(zip(TOC_IDS, P["toc"]))
    order = ["ob-usluge", "oblast", "cel", "metodiki", "statistika", "protivopokazaniya"]
    items = "".join(f'<li><a class="js-toc" href="#{sid}" data-toc="{sid}">{e(pairs[sid])}</a></li>' for sid in order)
    return f'''<div class="island js-island">
  <ul class="island__list" id="island-list">{items}</ul>
  <button class="island__btn" type="button" aria-expanded="false" aria-controls="island-list">
    <span class="island__cur js-island-cur">{e(P["toc"][0])}</span><span class="island__n js-island-n">1/{len(P["toc"])}</span>{B.CHEV}
  </button>
</div>'''


# ---------- фото с подписями (в макете — стеклянные карточки на лице; здесь — рядом с фото) ----------
def figure(slug, cards, title=None, intro_text=None, label=None, btn_desktop=True):
    """cards: [(номер, заголовок, текст)]. Фото — чистый исходник, ничего не лежит на лице."""
    items = "".join(f'''<article class="op-card js-reveal" style="--i:{i}">
      <span class="h4 op-card__n">{e(n)}</span>
      <div class="op-card__body"><h3 class="h4">{e(t)}</h3><p class="b muted op-card__text">{e(d)}</p>
      <a class="btn btn--secondary op-card__btn{"" if btn_desktop else " op-card__btn--m"}" href="#metodiki">Подробнее</a></div>
    </article>''' for i, (n, t, d) in enumerate(cards))
    top = ""
    if intro_text or label:
        top = f'<div class="op-fig__top">{f"<p class=b>{e(intro_text)}</p>" if intro_text else ""}{f"<p class=\"b op-fig__label\">{e(label)}</p>" if label else ""}</div>'
    h = head(title) if title else ""
    return f'''<section class="op-fig sec-line js-spy{" op-fig--titled" if title else ""}" id="oblast">{h}
  <div class="op-fig__grid">
    <div class="op-fig__photo js-reveal js-reveal--fade"><img src="{img(slug, "face")}" alt="" loading="lazy" width="1000" height="1128"></div>
    <div class="op-fig__body">{top}<div class="op-fig__cards track">{items}</div></div>
  </div>
</section>'''


# ---------- какие проблемы решает ----------
def problems(slug, title, sub, items, carousel=False):
    """items: [(иконка | None, заголовок, текст | None)]."""
    cards = []
    for i, (icon, t, d) in enumerate(items):
        ic = f'<span class="op-prob__ico">{ico(slug, icon, 64, 64)}</span>' if icon else ""
        txt = f'<p class="b muted">{e(d)}</p>' if d else ""
        cards.append(f'''<li class="op-prob{" op-prob--ico" if icon else ""}">
      {ic}<div class="op-prob__body"><h3 class="h4">{e(t)}</h3>{txt}</div>
      <a class="btn btn--secondary op-prob__btn" href="#metodiki">Подробнее</a>
    </li>''')
    nav = snav(title.replace("\n", " ")) if carousel else ""
    mod = " op-probs--ico" if items and items[0][0] else ""
    return f'''<section class="sec-line op-probs-sec js-spy{" js-carousel" if carousel else ""}" id="cel">{head(title, sub, nav, cls="" if carousel else "op-head--733")}
  <ul class="op-probs track{mod}{" js-track" if carousel else ""}">{"".join(cards)}</ul>
</section>'''


# ---------- методики (вкладки) ----------
def methods(slug, title, tabs, panels, notes=None):
    """panels: list of dict(title, text, adv=[...], note=str|None) или один dict."""
    plist = [panels] if isinstance(panels, dict) else list(panels)
    tb = "".join(
        f'<button class="op-tab js-tab-btn{" is-on" if i == 0 else ""}" type="button" role="tab" id="op-tab-{i}" '
        f'aria-selected="{"true" if i == 0 else "false"}" aria-controls="op-meth-{i}">{e(t)}</button>'
        for i, t in enumerate(tabs)
    )
    rendered_panels = []
    for i, p in enumerate(plist):
        adv = "".join(f'<li>{ico(slug, "check-circle", 34, 34, "op-adv__ico")}<span class="bl">{e(a)}</span></li>' for a in p["adv"])
        note = ""
        if p.get("note"):
            note = f'<p class="op-mnote">{ico(slug, "bang", 4, 18)}<span class="b">{e(p["note"])}</span></p>'
        hid = " hidden" if i > 0 else ""
        rendered_panels.append(
            f'''<div class="op-meth wrap js-tab-panel" role="tabpanel" id="op-meth-{i}" aria-labelledby="op-tab-{i}"{hid}>
    <div class="op-meth__photo"><img src="{img(slug, "method")}" alt="" loading="lazy" width="1100" height="959"></div>
    <div class="op-meth__body">
      <h3 class="h3">{e(p["title"])}</h3>
      <p class="bl op-meth__text">{e(p["text"])}</p>
      <p class="bl op-meth__lbl">Преимущества:</p>
      <ul class="op-adv">{adv}</ul>
      {note}
    </div>
  </div>'''
        )
    extra = ""
    if notes:
        extra = '<div class="op-mnotes wrap">' + "".join(f'<p class="b">{e(n)}</p>' for n in notes) + "</div>"
    return f'''<section class="sec-line op-meth-sec js-spy js-tabs" id="metodiki">{head(title)}
  <div class="op-tabs track" role="tablist">{tb}</div>
  {"".join(rendered_panels)}{extra}
</section>'''


# ---------- карточка-ссылка с миниатюрой ----------
def link_card(slug, image, text, btn, serif=False, image_m=None):
    pic = f'<img src="{img(slug, image)}" alt="" loading="lazy" width="206" height="200">'
    if image_m:
        pic = f'<picture><source media="(max-width: 767px)" srcset="{img(slug, image_m)}">{pic}</picture>'
    cls = "h4" if serif else "bl"
    return f'''<section class="op-lcard-sec">
  <div class="wrap"><div class="op-lcard js-reveal">
    <div class="op-lcard__thumb">{pic}</div>
    <p class="{cls} op-lcard__text">{e(text)}</p>
    <a class="btn btn--secondary op-lcard__btn" href="#podgotovka">{e(btn)}</a>
  </div></div>
</section>'''


# ---------- краткая статистика ----------
def stats(slug, title, items, photo=False):
    """items: [(число, текст)]. photo=True — фото справа (блефаропластика), иначе две колонки."""
    rows = "".join(f'''<div class="op-stat js-reveal" style="--i:{i % 2}">
      <span class="op-num">{e(n)}</span><p class="bl">{lines(t)}</p>
    </div>''' for i, (n, t) in enumerate(items))
    side = f'<div class="op-stats__photo js-reveal js-reveal--fade"><img src="{img(slug, "stats")}" alt="" loading="lazy" width="1000" height="1092"></div>' if photo else ""
    return f'''<section class="sec-line js-spy" id="statistika">{head(title)}
  <div class="op-stats wrap{" op-stats--photo" if photo else " op-stats--cols"}"><div class="op-stats__list">{rows}</div>{side}</div>
</section>'''


# ---------- стоимость ----------
def prices(title, items):
    """items: [(название, цена, старая цена | None)]."""
    cells = "".join(f'''<div class="price__item op-price">
      <h3 class="h4">{e(n)}</h3>
      <div class="op-price__val"><p class="h3">{e(money(p))}</p>{f'<p class="op-price__old">{e(money(o))}</p>' if o else ""}</div>
    </div>''' for n, p, o in items)
    return f'''<section class="sec-line op-prices-sec">{head(title)}
  <div class="price op-prices wrap">{cells}</div>
  <div class="op-more wrap">{more_btn("Показать ещё", R["uslugi"])}</div>
</section>'''


# ---------- как формируется стоимость ----------
def cost(slug, title, sub, items, extra_title, extra, note):
    li = "".join(f'<li><span class="prep__n">{i + 1:02d}</span><p>{e(t)}</p></li>' for i, t in enumerate(items))
    cards = "".join(f'<li class="op-chip"><p class="b">{e(t)}</p></li>' for t in extra)
    return f'''<section class="sec-line op-cost-sec">{head(title, sub, cls="op-head--733")}
  <div class="op-cost wrap">
    <div class="op-cost__main">
      <ol class="prep__list op-list">{li}</ol>
      <p class="op-xnote b">{ico(slug, "excl-dark", 28, 28)}{e(extra_title)}</p>
      <ul class="op-chips track">{cards}</ul>
    </div>
    <div class="op-cost__photo js-reveal js-reveal--fade">
      <img src="{img(slug, "cost")}" alt="" loading="lazy" width="1000" height="1138">
      <p class="op-glass b">{ico(slug, "excl-white", 34, 34)}<span>{e(note)}</span></p>
    </div>
  </div>
</section>'''


# ---------- подготовка ----------
def preparation(slug, intro_text, list_title, items, box=None, diet=None, limits=None, notice=None):
    li = "".join(f'<li><span class="prep__n">{i + 1:02d}</span><p>{e(t)}</p></li>' for i, t in enumerate(items))
    boxed = ""
    if box:
        paras = "".join(f"<p>{e(p.strip())}</p>" for p in box.replace("\r\n", "\n").split("\n\n") if p.strip())
        boxed = f'<div class="op-box bl">{paras}</div>'
    parts = [f'''<div class="prep op-prep wrap">
    <div class="prep__head op-prep__head"><div class="op-prep__intro"><h2 class="h2 js-reveal">Подготовка<br>к операции</h2><p class="bl muted">{e(intro_text)}</p></div>{boxed}</div>
    <div class="prep__main"><p class="bl">{e(list_title)}</p><ol class="prep__list op-list{" op-list--50" if box else ""}">{li}</ol></div>
  </div>''']
    check = ico(slug, "check", 16, 11, "ico-check")
    if diet:
        d = "".join(f'<li class="js-reveal" style="--i:{i}">{check}<p class="b">{e(t)}</p></li>' for i, t in enumerate(diet))
        parts.append(f'<div class="wrap sub-block"><p class="bl">Диета и образ жизни:</p><ul class="diet">{d}</ul></div>')
    if limits:
        lm = "".join(f'<li class="js-reveal" style="--i:{i}"><span class="h4">({i + 1:02d})</span><p class="h4">{e(t)}</p></li>' for i, t in enumerate(limits))
        parts.append(f'<div class="wrap sub-block"><p class="bl">Важные ограничения:</p><ul class="limits">{lm}</ul></div>')
    if notice:
        parts.append(f'<div class="wrap"><p class="notice op-notice b">{ico(slug, "excl-gray", 28, 28, "ico-info")}{e(notice)}</p></div>')
    return f'''<section class="sec-line prep-sec op-prep-sec" id="podgotovka">
  {"".join(parts)}
</section>'''


# ---------- этапы ----------
def stages(title, items):
    cols = "".join(f'''<li class="op-stage js-reveal" style="--i:{i}">
      <span class="h3 op-stage__n">{i + 1:02d}</span>
      <div class="op-stage__body"><h3 class="h3">{e(t)}</h3><p class="b">{e(d)}</p></div>
    </li>''' for i, (t, d) in enumerate(items))
    return f'''<section class="sec-line">{head(title)}
  <ol class="op-stages track">{cols}</ol>
</section>'''


def steps(slug, title, sub, items):
    """items: [(заголовок, текст | None, пометка | None)] — «1 ЭТАП», «2 ЭТАП»…"""
    cols = []
    for i, (t, d, note) in enumerate(items):
        txt = f'<p class="b muted">{e(d)}</p>' if d else ""
        nt = f'<p class="op-step__note b">{ico(slug, "excl-light", 28, 28)}{e(note)}</p>' if note else ""
        cols.append(f'''<li class="op-step{" op-step--text" if d else ""} js-reveal" style="--i:{i}">
      <span class="bl muted">{i + 1} ЭТАП</span>
      <div class="op-step__body"><h3 class="h4">{lines(t)}</h3>{txt}{nt}</div>
    </li>''')
    return f'''<section class="sec-line">{head(title, sub)}
  <ol class="op-steps track">{"".join(cols)}</ol>
</section>'''


# ---------- результаты ----------
def results(slug, sub, text, items, note):
    check = ico(slug, "check", 16, 11, "ico-check")
    li = "".join(f'<li>{check}<span class="bl">{e(t)}</span></li>' for t in items)
    txt = f'<p class="bl">{e(text)}</p>' if text else ""
    return f'''<section class="results op-results sec-line" id="rezultaty">
  <div class="results__photo js-reveal js-reveal--fade"><picture><source media="(max-width: 767px)" srcset="{img(slug, "result-m")}"><img src="{img(slug, "result")}" alt="" loading="lazy" width="1500" height="1449"></picture></div>
  <div class="results__body">
    <h2 class="h2 js-reveal">Результаты</h2>
    <p class="h3">{lines(sub)}</p>
    {txt}
    <ul class="results__list">{li}</ul>
    <p class="op-rnote">{ico(slug, "bang", 4, 18)}<span class="b muted">{e(note.strip())}</span></p>
  </div>
</section>'''


# ---------- примеры работ ----------
def cases(items):
    """items: [(до, после, заголовок, текст, врач | None, подписи на фото?, высокий кадр?)]."""
    out = []
    for before, after, title, text, doc, tags, tall in items:
        tg = '<span class="cmp__tag cmp__tag--b">до</span><span class="cmp__tag cmp__tag--a">после</span>' if tags else ""
        d = f'<a class="link" href="{R["vrach"]}">{e(doc)} {ARR}</a>' if doc else "<span>—</span>"
        out.append(f'''<article class="case">
      <div class="cmp js-compare{" cmp--tall" if tall else ""}" tabindex="0" role="slider" aria-label="Сравнение: до и после" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50">
        <img src="{after}" alt="После" loading="lazy">
        <img class="cmp__before" src="{before}" alt="До" loading="lazy">
        {tg}<span class="cmp__line"></span><span class="cmp__knob">{KNOB}</span>
      </div>
      <div class="case__body">
        <h3 class="h4">{e(title)}</h3>
        <p class="b">{e(text)}</p>
        <div class="case__doc b"><span>Врач:</span>{d}</div>
      </div>
    </article>''')
    return f'''<section class="sec-line op-cases js-carousel">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Примеры работ</h2>{snav("Примеры работ")}</div>
  <div class="track cases js-track">{"".join(out)}</div>
  <div class="sec-btn wrap"><a class="btn btn--secondary" href="{R['keisy']}">Показать все кейсы</a></div>
</section>'''


# ---------- мнение врача ----------
def opinion(slug, text, name, role):
    return f'''<section class="opinion op-opinion sec-line">
  <h2 class="h2 js-reveal">Мнение врача</h2>
  <blockquote class="h3 opinion__text js-reveal">{lines(text)}</blockquote>
  <figure class="opinion__doc js-reveal">
    <a href="{R['vrach']}"><img src="{img(slug, "opinion")}" alt="{e(name)}" loading="lazy" width="160" height="232"></a>
    <figcaption><a class="bl" href="{R['vrach']}">{e(name)}</a><span class="b">{e(role)}</span></figcaption>
  </figure>
</section>'''


# ---------- противопоказания ----------
def contra(slug, sub, items, notice, carousel=False):
    """items: [(заголовок, текст, кнопка «Подробнее»?)]."""
    li = "".join(f'''<li class="op-contra__item">
      <div class="op-contra__body"><h3 class="h4">{e(t)}</h3><p class="b">{e(d)}</p></div>
      {'<a class="btn btn--secondary op-contra__btn" href="#zapis">Подробнее</a>' if btn else ""}
    </li>''' for t, d, btn in items)
    nav = snav("Противопоказания") if carousel else ""
    w = "op-head--733" if carousel else "op-head--580"
    return f'''<section class="sec-line op-contra-sec js-spy{" js-carousel" if carousel else ""}" id="protivopokazaniya">{head("Противопоказания", sub, nav, cls=w)}
  <ul class="op-contra track{" js-track" if carousel else ""}">{li}</ul>
  <div class="wrap"><p class="notice op-notice b">{ico(slug, "excl-gray", 28, 28, "ico-info")}{e(notice)}</p></div>
</section>'''


# ---------- реабилитация ----------
def rehab(sub, items):
    """items: [(срок, текст)] — сетка 2×2."""
    cells = "".join(f'''<div class="op-rehab__item js-reveal" style="--i:{i % 2}">
      <p class="h2">{e(t)}</p><p class="bl">{e(d)}</p>
    </div>''' for i, (t, d) in enumerate(items))
    s = f'<p class="bl muted">{e(sub)}</p>' if sub else ""
    return f'''<section class="sec-line op-rehab-sec">
  <div class="op-rehab wrap">
    <div class="op-rehab__head"><h2 class="h2 js-reveal">Реабилитация</h2>{s}</div>
    <div class="op-rehab__grid">{cells}</div>
  </div>
</section>'''


def program(slug, text):
    return f'''<section class="op-prog-sec">
  <div class="wrap"><div class="op-prog js-reveal">
    <div class="op-prog__photo"><picture><source media="(max-width: 767px)" srcset="{img(slug, "rehab-m")}"><img src="{img(slug, "rehab")}" alt="" loading="lazy" width="1400" height="1029"></picture></div>
    <div class="op-prog__body"><p class="h2 op-prog__text">{e(text)}</p><a class="btn btn--secondary op-prog__btn" href="{R["pacientam"]}">Подробнее</a></div>
  </div></div>
</section>'''


def tips(intro_text, items):
    li = "".join(f'<li class="op-tip js-reveal" style="--i:{i}"><p class="b">{e(t)}</p></li>' for i, t in enumerate(items))
    return f'''<section class="op-tips-sec">
  <div class="wrap"><p class="bl muted op-tips__intro">{e(intro_text)}</p></div>
  <ul class="op-tips track">{li}</ul>
</section>'''


# ---------- видео ----------
def video(slug, title, text, doc):
    return f'''<section class="sec-line op-video-sec">{head("Видео")}
  <div class="wrap"><div class="op-video">
    <a class="op-video__media js-reveal js-reveal--fade" href="{R['video']}" aria-label="Смотреть видео: {e(title)}">
      <img src="{img(slug, "video")}" alt="" loading="lazy" width="1400" height="788">
      <span class="op-video__play">{ico(slug, "play", 60, 60)}</span>
    </a>
    <div class="op-video__body">
      <div class="op-video__text"><h3 class="h3">{e(title)}</h3><p class="b">{lines(text)}</p></div>
      <div class="case__doc b op-video__doc"><span>Врач:</span><a class="link" href="{R['vrach']}">{e(doc)} {ARR}</a></div>
    </div>
  </div></div>
  <div class="sec-btn wrap"><a class="btn btn--secondary" href="{R['video']}">Посмотреть все видео</a></div>
</section>'''


# ---------- общие блоки Главной с поправками под макет ----------
def doctors():
    """Тот же блок, что на Главной, с кнопкой «Показать всех врачей» (правка клиента №6)."""
    return B.doctors().replace('<section class="sec-line js-carousel" id="vrachi"', '<section class="sec-line op-docs js-carousel" id="vrachi"', 1)


def why():
    return B.stats().replace('<section class="sec-line">', f'<section class="sec-line why">{head("Почему выбирают нас")}', 1)


def awards():
    return B.awards().replace('<section class="sec-line">', '<section class="sec-line op-awards">', 1)


def faq(slug, items):
    """items: [(вопрос, ответ | None)] — ответы рендерятся на сервере."""
    plus = f'<img src="{SVC_ICO}/i-plus.svg" alt="" width="20" height="20">'
    out = []
    for q, a in items:
        if a:
            out.append(f'''<li class="op-faq__item"><details open>
        <summary class="faq__q"><span class="h4">{e(q)}</span>{plus}</summary>
        <div class="op-faq__a"><p class="b muted">Ответ врача:</p><p class="b op-faq__ans">{ico(slug, "answer", 20, 14)}<span>{e(a)}</span></p></div>
      </details></li>''')
        else:
            out.append(f'''<li class="faq__item js-faq-item">
        <button class="faq__head js-faq-toggle" type="button" aria-expanded="false"><span class="h4">{e(q)}</span>{plus}</button>
        <div class="faq__ans"><div class="faq__ans-in"><p class="b muted">{e(B.faq_answer(q))}</p></div></div>
      </li>''')
    return f'''<section class="sec-line">{head("Вопрос-ответ")}
  <div class="wrap"><ul class="faq op-faq">{"".join(out)}</ul>
  <a class="btn btn--secondary faq__ask" href="#zapis"><img src="{SVC_ICO}/i-pen.svg" alt="" width="20" height="20">Задать вопрос</a></div>
</section>'''


def media():
    logos = "".join(f'<li><img src="{SVC_ICO}/media{i + 1}.svg" alt="{e(n)}" loading="lazy"></li>' for i, n in enumerate(MEDIA))
    return f'''<section class="sec-line media-sec">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">О нас пишут</h2><a class="btn btn--secondary" href="{R['smi']}">Читать статьи</a></div>
  <div class="wrap"><ul class="media">{logos}</ul></div>
</section>'''


def literature(items):
    li = "".join(f'<li><p class="b">{e(t)}</p></li>' for t in items)
    return f'''<section class="sec-line op-lit-sec">
  <div class="op-lit wrap"><h2 class="h2 js-reveal">Список литературы</h2><ul class="op-lit__list">{li}</ul></div>
</section>'''


def verified(slug, doc, published, updated):
    return f'''<section class="op-ver-sec">
  <div class="op-ver wrap">
    <div class="op-ver__col"><h2 class="h3">Проверено врачом</h2>
      <a class="op-ver__doc" href="{R['vrach']}"><img src="{img(slug, "verified")}" alt="" loading="lazy" width="200" height="200"><span class="b">{e(doc)}</span></a></div>
    <div class="op-ver__col"><h2 class="h3">Дата публикации</h2><p class="b op-ver__val">{e(published)}</p></div>
    <div class="op-ver__col"><h2 class="h3">Дата обновления</h2><p class="b op-ver__val">{e(updated)}</p></div>
  </div>
</section>'''


def page(P, blocks):
    s = P["slug"]
    content = "\n".join(blocks + [island(P)])
    return f'{s}.html', S.page(P["doc_title"], content, css=CSS, desc=P["desc"],
                                       preload=(f'{img(s, "hero-1024")} 1024w, {img(s, "hero")} 1920w', "(max-width: 1920px) 100vw, 1920px"),
                                       body_class="svc op", main_class="page--svc page--op", inner=False)


def write(result):
    name, html = result
    (ROOT / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
