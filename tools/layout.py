"""Общий каркас страниц: обёртка документа, шапка внутренней страницы, хлебные крошки.

Страницы собираются так:
    import layout as S
    html = S.page("Пациентам — ОН КЛИНИК", content, css=["css/info.css"])
Шапка, мобильное меню и подвал берутся из build.py — их не копировать.
"""
from build import CITIES, NB, e, header, footer
from routes import R, href  # noqa: F401 — реэкспорт для страниц

HEAD_FONTS = '''<link rel="preload" href="/assets/fonts/onest-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/tenor-sans-400.woff2" as="font" type="font/woff2" crossorigin>'''


# плашка cookie: текст дословно из макета «cookies»; показывается до первого закрытия (app.js)
COOKIE = '''<div class="cookie js-cookie" hidden>
  <p>Пользуясь сайтом onclinic.ru, вы\u00a0<a href="#">соглашаетесь</a>\u00a0с\u00a0тем, что мы\u00a0используем cookie</p>
  <button class="cookie__close js-cookie-close" type="button" aria-label="Закрыть"><svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M1 1l12 12M13 1 1 13" stroke="#101010" stroke-width="1.3"/></svg></button>
</div>'''


CROSS = '<svg viewBox="0 0 31 31" aria-hidden="true"><path d="M.5.5l30 30M.5 30.5l30-30" fill="none" stroke="currentColor" stroke-linecap="round"/></svg>'
CLOSE_KIT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18" fill="none" stroke="currentColor" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'  # иконка «Закрыть» из UI-кита
CHECK = '<svg class="city-opt__check" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5 10 17.5 19 7" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# окно записи: оболочка — модальное окно из UI-кита (3.8, как «Оставить отзыв»), содержимое — форма блока записи
# «Записаться на консультацию» дословно; открывается всеми ссылками на форму записи (#zapis), см. app.js
ZMODAL = f'''<div class="rmodal js-zmodal" id="zmodal" aria-hidden="true">
  <div class="rmodal__shade js-modal-close"></div>
  <div class="rmodal__box" role="dialog" aria-modal="true" aria-labelledby="zmodal-title" tabindex="-1">
    <button class="rmodal__close js-modal-close" type="button" aria-label="Закрыть">{CROSS}</button>
    <div class="cta__head"><h2 class="h2" id="zmodal-title">Записаться на консультацию</h2><p class="bl">Запишитесь на бесплатную консультацию — администратор свяжется с{NB}вами</p></div>
    <form class="rmodal__form js-form" novalidate>
      <div class="rmodal__fields">
        <label class="rfield"><input name="name" type="text" placeholder="Имя*" autocomplete="name" aria-label="Имя" required></label>
        <label class="rfield"><input class="js-phone" name="phone" type="tel" placeholder="+7 (999) 123-45-67" autocomplete="tel" inputmode="tel" aria-label="Телефон" required></label>
        <label class="rfield"><input name="email" type="email" placeholder="Email*" autocomplete="email" aria-label="Email" required></label>
      </div>
      <label class="consent-check rmodal__consent">
        <input class="js-consent" type="checkbox" name="consent" required>
        <span>Я даю согласие на{NB}<a href="/pacientam">обработку персональных данных</a></span>
      </label>
      <button class="btn btn--primary zmodal__send" type="submit">Записаться</button>
      <div class="form-note-wrap" aria-live="polite">
        <p class="b form-note form-note--ok js-form-ok" hidden>Заявка отправлена! Администратор свяжется с вами в ближайшее время.</p>
        <p class="b form-note form-note--err js-form-err" hidden>Проверьте обязательные поля, телефон и согласие на обработку персональных данных.</p>
      </div>
    </form>
  </div>
</div>'''

# окно выбора города — макет «Выбор региона — 1920 / 390» (Ready concept); выбор подставляется в строку города (app.js)
CMODAL = f'''<div class="rmodal js-cmodal" id="cmodal" aria-hidden="true">
  <div class="rmodal__shade js-modal-close"></div>
  <div class="rmodal__box rmodal__box--city" role="dialog" aria-modal="true" aria-labelledby="cmodal-title" tabindex="-1">
    <button class="rmodal__close js-modal-close" type="button" aria-label="Закрыть">{CLOSE_KIT}</button>
    <h2 class="h2" id="cmodal-title">Выберите город</h2>
    <div class="city-list">{"".join(f'<button class="city-opt js-city-pick" type="button" data-city-pick="{c}"{' aria-current="true"' if i == 0 else ""}><span class="city-opt__text"><span class="h4">г.{NB}{c}</span><span class="b city-opt__sub">{e(t)}</span></span>{CHECK}</button>' for i, (c, t) in enumerate(CITIES))}</div>
  </div>
</div>'''

ASSET_V = "20261216b"

def doc(title, body, *, css=(), desc="", preload=None, body_class="", js=()):
    """Полный HTML-документ. Пути к файлам — от корня сайта."""
    if 'id="zapis"' not in body:  # формы записи на странице нет — ведём к форме на Главной
        body = body.replace('href="#zapis"', 'href="/#zapis"')
    links = "\n".join(f'<link rel="stylesheet" href="/{c.lstrip("/")}?v={ASSET_V}">' for c in ("styles.css", *css))
    if isinstance(preload, (tuple, list)):
        srcset, sizes = preload
        pre = f'\n<link rel="preload" as="image" imagesrcset="{e(srcset)}" imagesizes="{e(sizes)}" media="(min-width: 768px)">'
    elif preload:
        pre = f'\n<link rel="preload" href="/{preload.lstrip("/")}" as="image" media="(min-width: 768px)">'
    else:
        pre = ""
    scripts = "\n".join(f'<script src="/{j.lstrip("/")}?v={ASSET_V}" defer></script>' for j in ("app.js", *js))
    cls = f' class="{body_class}"' if body_class else ""
    return f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc or title)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#C1B8AE">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
{HEAD_FONTS}{pre}
{links}
<script>document.documentElement.classList.add("js")</script>
</head>
<body{cls}>
{body}
{ZMODAL}
{CMODAL}
{COOKIE}
{scripts}
</body>
</html>
'''


def page(title, content, *, css=(), desc="", preload=None, body_class="", js=(), main_class="", inner=True):
    """Страница целиком: шапка + <main> + подвал. inner=True — шапка не лежит поверх контента (отступ сверху)."""
    cls = " ".join(x for x in ("page", "page--inner" if inner else "", main_class) if x)
    body = "\n".join([header(), f'<main class="{cls}">', content, "</main>", footer()])
    return doc(title, body, css=css, desc=desc, preload=preload, body_class=body_class, js=js)


CRUMB_CHEV = '<svg class="chev" viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/></svg>'

CRUMB_MENUS = {
    "услуги": ("Все услуги", R["uslugi"], [
        ("Пластическая хирургия", R["plastika"]),
        ("Косметология", R["kosmetologiya"]),
        ("Блефаропластика", R["blefaroplastika"]),
        ("Ринопластика", R["rinoplastika"]),
        ("Биоревитализация", R["biorevitalizaciya"]),
        ("Проблемы и решения", R["problemy"]),
        ("Оборудование", R["oborudovanie"]),
    ]),
    "пластическая хирургия": ("Все операции пластики", R["plastika"], [
        ("Блефаропластика", R["blefaroplastika"]),
        ("Ринопластика", R["rinoplastika"]),
        ("Кейсы работ", R["keisy"]),
        ("Врачи", R["vrachi"]),
        ("Акции", R["akcii"]),
    ]),
    "пластика лица": ("Все услуги «Пластика лица»", R["plastika"], [
        ("Блефаропластика", R["blefaroplastika"]),
        ("Ринопластика", R["rinoplastika"]),
        ("Кейсы работ", R["keisy"]),
        ("Акции", R["akcii"]),
    ]),
    "косметология": ("Вся косметология", R["kosmetologiya"], [
        ("Биоревитализация", R["biorevitalizaciya"]),
        ("Средства по уходу", R["uhod"]),
        ("Оборудование", R["oborudovanie"]),
        ("Проблемы и решения", R["problemy"]),
    ]),
    "о клинике": ("О центре ОН КЛИНИК", R["administraciya"], [
        ("Наши клиники", R["kliniki"]),
        ("Администрация", R["administraciya"]),
        ("Лицензии и сертификаты", R["licenzii"]),
        ("Оборудование", R["oborudovanie"]),
        ("СМИ о нас", R["smi"]),
        ("Вакансии", R["vakansii"]),
    ]),
    "о центре": ("О центре ОН КЛИНИК", R["administraciya"], [
        ("Наши клиники", R["kliniki"]),
        ("Администрация", R["administraciya"]),
        ("Лицензии и сертификаты", R["licenzii"]),
        ("Оборудование", R["oborudovanie"]),
        ("СМИ о нас", R["smi"]),
        ("Вакансии", R["vakansii"]),
    ]),
    "наши клиники": ("Все клиники сети", R["kliniki"], [
        ("Клиника на Таганской", R["klinika"]),
        ("Лицензии и сертификаты", R["licenzii"]),
        ("Врачи клиник", R["vrachi"]),
    ]),
    "врачи": ("Все врачи ОН КЛИНИК", R["vrachi"], [
        ("Еременко Валерий Сергеевич", R["vrach"]),
        ("Администрация клиники", R["administraciya"]),
        ("Отзывы пациентов", R["otzyvy"]),
    ]),
    "пациентам": ("Раздел «Пациентам»", R["pacientam"], [
        ("Кредит и рассрочка", R["kredit"]),
        ("Вопрос-ответ", R["faq"]),
        ("Средства по уходу", R["uhod"]),
        ("Акции клиники", R["akcii"]),
        ("Отзывы пациентов", R["otzyvy"]),
        ("Beauty Блог", R["blog"]),
    ]),
    "акции": ("Все акции клиники", R["akcii"], [
        ("Грудь «под ключ» — 260 000 ₽", R["lending"]),
        ("Маммопластика со скидкой 50%", R["novost"]),
        ("Ринопластика со скидкой 50%", R["rinoplastika"]),
    ]),
    "новости": ("Все новости клиники", R["novosti"], [
        ("Результат ментопластики", R["novost_detail"]),
        ("Акции клиники", R["akcii"]),
        ("СМИ о нас", R["smi"]),
        ("Beauty Блог", R["blog"]),
    ]),
    "кейсы": ("Все кейсы до / после", R["keisy"], [
        ("Липосакция (пример кейса)", R["keis"]),
        ("Блефаропластика", R["blefaroplastika"]),
        ("Ринопластика", R["rinoplastika"]),
    ]),
    "оборудование": ("Всё оборудование клиники", R["oborudovanie"], [
        ("Кислородная камера O2one-H810", R["apparat"]),
        ("Косметология", R["kosmetologiya"]),
    ]),
    "проблемы и решения": ("Все проблемы и решения", R["problemy"], [
        ("Носогубные складки", R["problema"]),
        ("Биоревитализация", R["biorevitalizaciya"]),
        ("Блефаропластика", R["blefaroplastika"]),
        ("Ринопластика", R["rinoplastika"]),
    ]),
    "вакансии": ("Все вакансии ОН КЛИНИК", R["vakansii"], [
        ("Врач пластический хирург", R["vakansiya"]),
        ("Администрация", R["administraciya"]),
        ("Наши клиники", R["kliniki"]),
    ]),
}


def _crumb_is_current(item_label, cur_label):
    if not cur_label:
        return False
    a = item_label.strip().lower()
    b = cur_label.strip().lower()
    return a == b or (len(b) >= 4 and a.startswith(b.split("(")[0].strip()))


def render_crumbs(trail, nav_class="crumbs-in", extra_attrs=""):
    """Хлебные крошки с выпадающим списком соседних разделов/услуг для промежуточных уровней."""
    last = len(trail) - 1
    cur_label = trail[-1][0] if trail else ""
    nodes = ['<a class="crumb-link" href="/">главная</a>']
    for i, (label, link) in enumerate(trail):
        menu = CRUMB_MENUS.get(label.strip().lower()) if i < last else None
        if menu:
            head_label, head_href, items = menu
            links = []
            for item_label, item_href in items:
                cur_cls = " is-cur" if _crumb_is_current(item_label, cur_label) else ""
                links.append(f'<a class="crumb-dd__link{cur_cls}" role="menuitem" href="{item_href}">{e(item_label)}</a>')
            node = (
                f'<span class="crumb-dd js-crumb-dd">'
                f'<button class="crumb-dd__btn js-crumb-btn" type="button" aria-expanded="false" aria-haspopup="true">{e(label)}{CRUMB_CHEV}</button>'
                f'<span class="crumb-dd__menu" role="menu">'
                f'<a class="crumb-dd__head" role="menuitem" href="{head_href}">{e(head_label)}</a>'
                f'<span class="crumb-dd__sep" aria-hidden="true"></span>'
                f'{"".join(links)}</span></span>'
            )
        elif link and i < last:
            node = f'<a class="crumb-link" href="{link}">{e(label)}</a>'
        else:
            aria = ' aria-current="page"' if i == last else ""
            cls = ' class="crumb-cur"' if i == last else ' class="crumb-txt"'
            node = f'<span{cls}{aria}>{e(label)}</span>'
        nodes.append(node)
    sep = '<span class="crumb-sep" aria-hidden="true">—</span>'
    attrs = f" {extra_attrs.strip()}" if extra_attrs else ""
    return f'<nav class="{nav_class}" aria-label="Хлебные крошки"{attrs}>{sep.join(nodes)}</nav>'


def crumbs(trail):
    """trail: [("услуги", R["uslugi"]), ("пациентам", None)] — «главная» добавляется сама; промежуточные уровни с меню раскрываются вниз."""
    return render_crumbs(trail, nav_class="crumbs-in")


def phead(title, trail, lead=None, extra=""):
    """Шапка внутренней страницы по макетам «Пациентам», «Новости», «Врачи»…: крошки, H1, вводный абзац."""
    lead_html = f'<p class="bl phead__lead">{e(lead)}</p>' if lead else ""
    return f'''<section class="phead wrap">
  {crumbs(trail)}
  <h1 class="h1 phead__title js-reveal">{e(title)}</h1>
  {lead_html}{extra}
</section>'''
