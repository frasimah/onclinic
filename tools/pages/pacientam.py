#!/usr/bin/env python3
"""Пациентам — по макету «Пациентам — 1920» (2068:4414) / «— 390 (mobile)» (3558:31069). Собрать: python3 tools/pages/pacientam.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _info import CSS, R, S, e, shead, write  # noqa: E402

SLUG = "pacientam"
IMG = f"/assets/img/{SLUG}"
LEAD = "Всё, что может понадобиться до и после приёма: как оплатить, что почитать перед процедурой, где посмотреть результаты и задать вопрос врачу."
CARDS = [
    ("loyal", "Программа лояльности", "Накопительная система скидок, сертификаты и акционные предложения", "#"),
    ("kredit", "Кредит и рассрочка", "Рассрочка 0% без переплат, оформление в клинике от 15 минут", R["kredit"]),
    ("care", "Средства по уходу", "Профессиональная косметика Gatineau, Danne, Christina и DermaQuest", R["uhod"]),
    ("cases", "Примеры работ", "Фотографии до и после — с письменного согласия пациентов", R["keisy"]),
    ("faq", "Вопрос-ответ", "Врачи отвечают на вопросы пациентов о процедурах и восстановлении", R["faq"]),
    ("problems", "Проблемы и решения", "Статьи о том, какая методика подходит под конкретную задачу", R["problemy"]),
    ("blog", "BEAUTY БЛОГ", "Новости клиники, разборы процедур и истории пациентов", R["blog"]),
    ("reviews", "Отзывы", "Что пишут пациенты после операций и косметологических курсов", R["otzyvy"]),
]
PREP = [
    ("Предоперационное обследование", "Какие анализы сдать перед пластикой и сколько они действительны"),
    ("Анестезия", "Виды наркоза, как проходит и что важно сообщить анестезиологу"),
    ("Вопросы о наркозе", "Разбор самых частых страхов пациентов перед общим наркозом"),
]


def sections():
    cards = "".join(f'''<article class="pc-card js-reveal" style="--i:{i % 2}">
      <a class="pc-card__photo" href="{link}" tabindex="-1" aria-hidden="true"><img src="{IMG}/{img}.webp" alt="" loading="lazy" width="520" height="390"></a>
      <div class="pc-card__body">
        <h2 class="info-t">{e(title)}</h2>
        <p class="bl muted">{e(text)}</p>
        <a class="btn btn--secondary pc-card__btn" href="{link}">Подробнее</a>
      </div>
    </article>''' for i, (img, title, text, link) in enumerate(CARDS))
    return f'<section class="wrap"><div class="pc-grid">{cards}</div></section>'


def prep():
    items = "".join(f'<li class="js-reveal" style="--i:{i}"><h3 class="h4">{e(t)}</h3><p class="bl muted">{e(d)}</p><a class="btn btn--secondary pc-prep__btn" href="{R["faq"]}">Подробнее</a></li>' for i, (t, d) in enumerate(PREP))
    return f'''<section class="sec-line pc-prep-sec">{shead("Перед приёмом", 100, 50)}
  <div class="wrap"><ul class="pc-prep">{items}</ul></div>
</section>'''


def build():
    content = "\n".join([S.phead("Пациентам", [("пациентам", None)], lead=LEAD), sections(), prep()])
    return f"{SLUG}.html", S.page("Пациентам — ОН КЛИНИК", content, css=CSS, main_class="info info--pacientam")


if __name__ == "__main__":
    write(build)
