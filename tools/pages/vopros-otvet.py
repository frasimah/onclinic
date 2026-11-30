#!/usr/bin/env python3
"""Вопрос-ответ — по макету «Вопрос-ответ» (1939:1307) / «Вопрос-ответ — 390 (mobile)» (3558:29710).
Собрать: python3 tools/pages/vopros-otvet.py
Ответ в макете есть только у первого вопроса (он же раскрыт) — он сделан аккордеоном, остальные строки статичны."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _info import CSS, JS, B, S, e, write  # noqa: E402

SLUG = "vopros-otvet"
ICO = f"/assets/icons/{SLUG}"
CHIPS = ["Все направления", "Пластическая хирургия", "Косметология", "Трихология", "Медицинский маникюр и педикюр"]
Q2 = ("После операции нижних век, через сколько можно забеременеть ?", "Козаева Нонна", None)
Q3 = ("Делаете ли вы блефаропластику вич больным на терапии без определения копий вич?", "Гриша", None)
Q4 = ("Будут ли видны шрамы после блефаропластики?", "Ольга", None)
QA = [("Отек после операции сохраняется неделю. Это нормально?", "Пациент",
       "Да, послеоперационный отек и гематомы могут сохраняться до двух недель. Это считается нормой.")] + [Q2, Q3, Q4] * 4


def toolbar():
    chips = "".join(f'<span class="qa-chip{" is-on" if i == 0 else ""}">{e(c)}</span>' for i, c in enumerate(CHIPS))
    return f'''<div class="qa-bar">
    <a class="btn btn--primary qa-ask-m" href="#zapis">Задать вопрос</a>
    <div class="qa-filter"><span class="b qa-filter__lbl">Направление</span><div class="track qa-chips">{chips}</div></div>
    <a class="btn btn--secondary qa-ask-d" href="#zapis">Задать вопрос</a>
  </div>'''


def item(i, q, who, answer):
    ico = '<span class="qa-ico" aria-hidden="true"></span>'
    if not answer:
        return f'''<li class="qa-item"><div class="qa-q"><h2 class="h4 qa-q__t">{e(q)}</h2>{ico}</div><p class="b qa-who">{e(who)}</p></li>'''
    return f'''<li class="qa-item is-open" data-qa>
      <h2 class="qa-h"><button class="qa-q" type="button" aria-expanded="true" aria-controls="qa-{i}"><span class="h4 qa-q__t">{e(q)}</span>{ico}</button></h2>
      <p class="b qa-who">{e(who)}</p>
      <div class="qa-a" id="qa-{i}" role="region"><div><div class="qa-box">
        <p class="b">Ответ врача:</p>
        <p class="b qa-box__row"><img src="{ICO}/arrow.svg" alt="" width="20" height="14">{e(answer)}</p>
      </div></div></div>
    </li>'''


def questions():
    items = "".join(item(i, *qa) for i, qa in enumerate(QA, 1))
    return f'''<section class="wrap qa-sec">
  <ul class="qa-list">{items}</ul>
  <div class="qa-more"><button class="btn btn--secondary" type="button">Показать ещё</button></div>
</section>'''


def build():
    content = "\n".join([S.phead("Вопрос-ответ", [("вопрос-ответ", None)], extra=toolbar()), questions(), B.cta(), B.addresses()])
    return f"{SLUG}.html", S.page("Вопрос-ответ — ОН КЛИНИК", content, css=CSS, js=JS, main_class="info info--faq")


if __name__ == "__main__":
    write(build)
