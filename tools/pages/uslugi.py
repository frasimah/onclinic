#!/usr/bin/env python3
"""Страница «Услуги» — каталог по четырём направлениям. Тексты — дословно из макетов «Услуги — 1920» / «Услуги — 390 (mobile)».
Собрать: python3 tools/pages/uslugi.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _sections as X  # noqa: E402
from _sections import ARR, B, NB, R, e  # noqa: E402
from routes import by_label  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import layout as S  # noqa: E402

SLUG = "uslugi"
LEAD = "Четыре направления ОН КЛИНИК: пластическая хирургия, косметология, трихология, медицинский маникюр и педикюр. Точная стоимость определяется на консультации — она зависит от объёма вмешательства и выбранной методики."

TRI = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M6 7h8l-4 6z" fill="currentColor"/></svg>'
FROM, PRICE, OLD = f"от 41{NB}825 ₽", f"41{NB}825 ₽", f"319{NB}390 руб."

LIPO = ["Липосакция 360°", "Вибрационная липосакция PAL LipoSculptor", "Липосакция бедер", "Липосакция боков",
        "Липосакция голеней", "Липосакция живота", "Липосакция коленей", "Липосакция подмышек"]
BODY = ["Маммопластика (пластика груди)", "Брахиопластика", "Абдоминопластика (пластика живота)",
        "Глютеопластика (пластика ягодиц)", "Круропластика (пластика голеней)", "Липомоделирование фигуры"]


def item(name, level, price=None, children=None, is_open=False, old=OLD):
    """Строка каталога. children=None — вложенных услуг в макете нет (стрелка только как в макете, без раскрытия).
    old=None — без зачёркнутой цены."""
    return dict(name=name, level=level, price=price, children=children, open=is_open, old=old)


# раскрыт, как в макете: «Пластика тела» → «Липосакция» → восемь видов липосакции
CATS = [
    ("plasticheskaya-hirurgiya", "Пластическая хирургия", R["plastika"], "Anti-age технологии в Москве: эстетичный результат, минимальное вмешательство", [
        item("Пластика лица", 0, children=[item("Блефаропластика", 1, f"от 63{NB}250 ₽", old=None),
                                           item("Ринопластика", 1, f"от 199{NB}000 ₽", old=None)]),
        item("Пластика тела", 0, children=[item("Липосакция", 1, FROM, [item(n, 2, PRICE) for n in LIPO], True)]
             + [item(n, 1, FROM) for n in BODY], is_open=True),
        item("Женская интимная пластика", 0),
        item("Пластика для мужчин", 0)]),
    ("kosmetologiya", "Косметология", R["kosmetologiya"], "Клиника антивозрастной медицины: гладкая кожа, удаление причин проблем. Всё как в Европе", [
        item(n, 0) for n in ["Инъекционная косметология", "Аппаратная косметология", "Коррекция фигуры", "Косметология для мужчин",
                             "Лазерная косметология", "Пилинги и уходы за кожей", "Терапевтическая косметология",
                             "Удаление образований и дефектов кожи"]]),
    ("trihologiya", "Трихология", None, "Трихологи: проблемы волос и кожи головы. Авторская пересадка при любом облысении", [
        item(n, 0) for n in ["Лечение выпадения волос", "Лечение перхоти", "Лечение волос", "Дарсонвализация", "Диагностика",
                             "Мезотерапия", "Озонотерапия", "Плазмотерапия"]]),
    ("manikyur", "Медицинский маникюр и педикюр", None, "Медицинский маникюр и педикюр: стерильно, косметика, Германия. Без операции: мозоли, вросшие ногти, грибок", [
        item(n, 0) for n in ["Маникюр", "Педикюр", "Удаление мозолей", "Уход за проблемной стопой"]]),
]


def row(it):
    lv, name = it["level"], it["name"]
    p_cls = "sx-row__price sx-row__price--sale" if it["old"] else "sx-row__price"
    price = f'<p class="{p_cls}"><span class="sx-row__now">{it["price"]}</span>{f'<s class="lbl muted">{it["old"]}</s>' if it["old"] else ""}</p>' if it["price"] else ""
    tog = ""
    expandable = lv < 2 and bool(it["children"])
    if lv < 2:
        if it["children"]:
            tog = f'<button class="sx-row__tog js-sx-tog" type="button" aria-expanded="{"true" if it["open"] else "false"}" aria-label="{e(name)}: показать услуги">{TRI}</button>'
        else:
            tog = f'<span class="sx-row__tog" aria-hidden="true">{TRI}</span>'
    name_cls = "h4" if lv == 0 else "bl"
    first, _, last = name.rpartition(" ")  # стрелка на телефоне не отрывается от последнего слова
    label = f'{e(first)} <span class="sx-nw">{e(last)}{ARR}</span>' if first else f'<span class="sx-nw">{e(last)}{ARR}</span>'
    exp_cls = " sx-row--expandable js-sx-row" if expandable else ""
    return f'''<div class="sx-row sx-row--l{lv}{exp_cls}">
        <a class="sx-row__name {name_cls}" href="{by_label(name)}">{label}</a>{price}
        <a class="btn btn--secondary sx-row__btn" href="{by_label(name)}">Подробнее</a>{tog}
      </div>'''


def tree(items):
    out = []
    for it in items:
        sub = ""
        if it["children"]:
            box = " sx-sub__in--boxes" if it["level"] == 1 else ""
            sub = f'<div class="sx-sub"><div class="sx-sub__in{box}">{tree(it["children"])}</div></div>'
        cls = f'sx-item sx-item--l{it["level"]} js-sx-item' + (" is-open" if it["open"] else "")
        out.append(f'<div class="{cls}">{row(it)}{sub}</div>')
    return "".join(out)


def catalog():
    parts = []
    for sid, title, link, lead, items in CATS:
        t = e(title).replace("маникюр и", "маникюр<br>и")  # перенос строки — как в макете
        t = f'<a href="{link}">{t}</a>' if link else t
        parts.append(f'''<section class="sx-cat js-sx-cat" id="{sid}">
  <div class="sx-cat__head wrap"><h2 class="sx-cat__title js-reveal">{t}</h2><p class="sx-cat__lead">{e(lead)}</p></div>
  <div class="sx-list wrap">{tree(items)}</div>
</section>''')
    return "\n".join(parts)


def tools():
    filters = "".join(f'<a class="sx-filter" href="#{sid}"><span>{e(title)}</span></a>' for sid, title, *_ in CATS)
    return f'''<div class="sx-tools">
  <div class="wrap"><label class="sx-search"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="7" cy="7" r="6.5" fill="none" stroke="currentColor"/><path d="m12 12 5.5 5.5" stroke="currentColor"/></svg><input class="js-sx-search" type="search" placeholder="Поиск по услугам" aria-label="Поиск по услугам"></label></div>
  <nav class="sx-filters track" aria-label="Направления">{filters}</nav>
</div>'''


def notfound():
    return f'''<section class="sx-nf-sec wrap">
  <div class="sx-nf">
    <div class="sx-nf__text"><h2 class="sx-cat__title">Не нашли нужную услугу?</h2><p class="b muted">Стоимость зависит от объёма вмешательства и методики — точную цифру врач называет на консультации. Оставьте контакты, перезвоним в течение рабочего дня.</p></div>
    <a class="btn btn--primary" href="#zapis">Записаться на консультацию</a>
  </div>
</section>'''


def build():
    content = "\n".join([
        S.phead("Услуги", [("услуги", None)], lead=LEAD),
        tools(), catalog(), notfound(), B.addresses(),
    ])
    html = S.page("Услуги — ОН КЛИНИК", content, css=["css/sections.css"], main_class="page--sx page--uslugi", js=["js/sections.js"],
                  desc="Тестовая страница ОН КЛИНИК: каталог услуг.")
    return f"{SLUG}.html", html


if __name__ == "__main__":
    X.write(*build())
