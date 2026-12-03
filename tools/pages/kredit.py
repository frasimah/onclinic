#!/usr/bin/env python3
"""Кредит и рассрочка — по макету «Кредит и рассрочка — 1920» (2068:4224) / «— 390 (mobile)» (3558:30663).
Собрать: python3 tools/pages/kredit.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _info import CSS, B, R, S, e, shead, write  # noqa: E402

SLUG = "kredit"
IMG = f"/assets/img/{SLUG}"
LEAD = "Рассрочка без переплат, чтобы заботиться о красоте уже сегодня."
COND = [
    ("0%", "Рассрочка без процентов и без скрытых условий"),
    ("15 минут", "Оформление прямо в клинике, без визита в банк"),
    ("Все услуги", "Рассрочка распространяется на любую услугу клиники"),
    ("Индивидуально", "Условия выплат подбираются под ваш бюджет"),
]
STEPS = [
    ("1 ШАГ", "Заявка", "Заполните форму на сайте или обратитесь к администратору клиники"),
    ("2 ШАГ", "Решение банка", "Мы сотрудничаем с крупнейшими банками — ответ приходит быстро"),
    ("3 ШАГ", "Оформление", "Подписание документов занимает от 15 минут, прямо в клинике"),
    ("4 ШАГ", "Процедура", "Записываемся на удобную дату — оплата частями уже действует"),
]


def head():
    photo = f'''<div class="kr-photo js-reveal js-reveal--fade"><img src="{IMG}/hero.webp" srcset="{IMG}/hero-900.webp 900w, {IMG}/hero.webp 1770w"
    sizes="(max-width: 1023px) 100vw, 47vw" alt="Консультация по рассрочке" width="1770" height="1180" fetchpriority="high"></div>'''
    return f'<div class="kr-head">{S.phead("Кредит и рассрочка", [("пациентам", R["pacientam"]), ("кредит и рассрочка", None)], lead=LEAD, extra=photo)}</div>'


def conditions():
    items = "".join(f'<li class="js-reveal" style="--i:{i % 2}"><p class="h3">{e(v)}</p><p class="bl muted">{e(t)}</p></li>' for i, (v, t) in enumerate(COND))
    return f'<section class="sec-line"><div class="wrap"><ul class="kr-cond">{items}</ul></div></section>'


def steps():
    items = "".join(f'''<li class="kr-step js-reveal" style="--i:{i}">
      <span class="info-cap">{e(n)}</span><h3 class="h3">{e(t)}</h3><p class="bl muted">{e(d)}</p>
    </li>''' for i, (n, t, d) in enumerate(STEPS))
    return f'''<section class="sec-line">{shead("Как оформить", 108, 50)}
  <div class="wrap"><ol class="kr-steps">{items}</ol></div>
</section>'''


def build():
    content = "\n".join([head(), conditions(), steps(), B.cta()])
    return f"{SLUG}.html", S.page("Кредит и рассрочка — ОН КЛИНИК", content, css=CSS, main_class="info info--kredit")


if __name__ == "__main__":
    write(build)
