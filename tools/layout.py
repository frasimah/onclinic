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

def doc(title, body, *, css=(), desc="", preload=None, body_class="", js=()):
    """Полный HTML-документ. Пути к файлам — от корня сайта."""
    if 'id="zapis"' not in body:  # формы записи на странице нет — ведём к форме на Главной
        body = body.replace('href="#zapis"', 'href="/#zapis"')
    links = "\n".join(f'<link rel="stylesheet" href="/{c.lstrip("/")}">' for c in ("styles.css", *css))
    if isinstance(preload, (tuple, list)):
        srcset, sizes = preload
        pre = f'\n<link rel="preload" as="image" imagesrcset="{e(srcset)}" imagesizes="{e(sizes)}" media="(min-width: 768px)">'
    elif preload:
        pre = f'\n<link rel="preload" href="/{preload.lstrip("/")}" as="image" media="(min-width: 768px)">'
    else:
        pre = ""
    scripts = "\n".join(f'<script src="/{j.lstrip("/")}" defer></script>' for j in ("app.js", *js))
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


def crumbs(trail):
    """trail: [("услуги", R["uslugi"]), ("пациентам", None)] — «главная» добавляется сама; пункт без ссылки — текстом, последний — текущая страница."""
    last = len(trail) - 1
    parts = ['<a href="/">главная</a>'] + [
        f'<a href="{link}">{e(label)}</a>' if link else f'<span{" aria-current=\"page\"" if i == last else ""}>{e(label)}</span>'
        for i, (label, link) in enumerate(trail)]
    return f'<nav class="crumbs-in" aria-label="Хлебные крошки">{"".join(parts)}</nav>'


def phead(title, trail, lead=None, extra=""):
    """Шапка внутренней страницы по макетам «Пациентам», «Новости», «Врачи»…: крошки, H1, вводный абзац."""
    lead_html = f'<p class="bl phead__lead">{e(lead)}</p>' if lead else ""
    return f'''<section class="phead wrap">
  {crumbs(trail)}
  <h1 class="h1 phead__title js-reveal">{e(title)}</h1>
  {lead_html}{extra}
</section>'''
