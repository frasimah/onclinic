#!/usr/bin/env python3
"""Оборудование / O2one-H810. Тексты — дословно из макета «Оборудование / O2one-H810 — 1920» / «— 390 (mobile)».
Собрать: python3 tools/pages/oborudovanie-o2one-h810.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import _places as P  # noqa: E402
import build as B  # noqa: E402
import layout as S  # noqa: E402
from build import e  # noqa: E402
from routes import R  # noqa: E402

SLUG = "oborudovanie-o2one-h810"
TITLE = "Камера кислородная O2one-H810 MEDIconet"
LEAD = "Нормобарическая оксигенотерапия — насыщение крови и тканей кислородом при нормальном давлении."
FACTS = [("Метод", "Оксигенотерапия"), ("Давление", "Нормобарическое"), ("Этап", "Реабилитация"), ("Направление", "Пластическая хирургия")]
HOW = "В камере создаётся минимальное избыточное давление, при котором кислород активнее растворяется в плазме крови и доходит до тканей, куда хуже поступает через капилляры. Это ускоряет обменные процессы и регенерацию."
EFFECTS = ["Ускорение реабилитации после пластических операций", "Снижение риска осложнений, отёков и боли",
           "Улучшение регенерации и структуры кожи", "Уменьшение выраженности рубцов",
           "Улучшение микроциркуляции и вывод метаболитов", "Стимуляция клеточного обновления"]
AREAS = ["После пластических операций", "Кардиология", "Эндокринология", "Неврология", "Спортивная медицина",
         "Хронические заболевания", "Состояние кожи", "Реабилитация после травм"]
AREAS_NOTE = "Минимальное избыточное давление почти не даёт противопоказаний, что делает метод безопасным для многих пациентов. Окончательное решение принимает врач."
# (картинка, вписать целиком?, название, описание); None — в макете фото ещё нет
OTHER = [("rshock.webp", True, "Аппарат R-SHOCK для ТЕКАР-терапии", "Снимает боль, воспаление и отёки за 3–5 минут"),
         ("pal.webp", False, "PAL LipoSculptor", "Вибрационная липосакция с минимальной травматичностью"),
         (None, False, "Е-1000 Bio-Ultimate", "Микротоковая терапия для лимфодренажа и заживления")]


def hero():
    facts = "".join(f'<div><dt>{e(t)}</dt><dd class="h4">{e(v)}</dd></div>' for t, v in FACTS)
    return f'''<section class="pl-ahero wrap">
  {S.crumbs([("оборудование", R["oborudovanie"]), ("кислородная камера O2one-H810", None)])}
  <div class="pl-ahero__grid">
    <div class="pl-ahero__top">
      <h1 class="pl-ahero__title js-reveal">{e(TITLE)}</h1>
      <p class="bl muted pl-ahero__lead js-reveal" style="--i:1">{e(LEAD)}</p>
    </div>
    <div class="pl-ahero__photo js-reveal js-reveal--fade">{P.img(SLUG, "hero.webp", TITLE, 1264, 841, lazy=False)}</div>
    <div class="pl-ahero__bot">
      <dl class="pl-facts js-reveal" style="--i:2">{facts}</dl>
      <a class="btn btn--primary pl-ahero__btn" href="#zapis">Записаться на процедуру</a>
    </div>
  </div>
</section>'''


def how():
    return f'''<section class="sec-line pl-a-sec pl-a-how">
  <h2 class="pl-a-h wrap js-reveal">Как это работает</h2>
  <p class="pl-a-how__text wrap js-reveal" style="--i:1">{e(HOW)}</p>
</section>'''


def effects():
    items = "".join(f'<li class="js-reveal" style="--i:{i}">{e(t)}</li>' for i, t in enumerate(EFFECTS))
    return f'''<section class="sec-line pl-a-sec">
  <h2 class="pl-a-h wrap js-reveal">Что даёт после операции</h2>
  <div class="wrap"><ul class="pl-effects">{items}</ul></div>
</section>'''


def areas():
    chips = "".join(f'<li>{e(t)}</li>' for t in AREAS)
    return f'''<section class="sec-line pl-areas">
  <h2 class="pl-a-h js-reveal">Где применяется</h2>
  <ul class="pl-areas__list">{chips}</ul>
  <p class="pl-areas__note">{e(AREAS_NOTE)}</p>
</section>'''


def other():
    cards = []
    for i, (src, fit, title, desc) in enumerate(OTHER):
        pic = P.img(SLUG, src, title, cls="is-fit" if fit else "") if src else ""
        cards.append(f'''<article class="pl-oth js-reveal" style="--i:{i}">
      <a class="pl-oth__photo" href="{R['apparat']}" tabindex="-1" aria-hidden="true">{pic}</a>
      <h3 class="h4"><a href="{R['apparat']}">{e(title)}</a></h3>
      <p class="pl-oth__desc">{e(desc)}</p>
      <a class="btn btn--secondary pl-oth__more" href="{R['apparat']}">Подробнее</a>
    </article>''')
    return f'''<section class="sec-line pl-a-sec pl-a-other">
  <h2 class="pl-a-h wrap js-reveal">Другое оборудование</h2>
  <div class="pl-oths js-track">{"".join(cards)}</div>
</section>'''


def build():
    content = "\n".join([hero(), how(), effects(), areas(), other(), B.cta(), B.addresses()])
    return f"{SLUG}.html", S.page(f"{TITLE} — ОН КЛИНИК", content, css=P.CSS, main_class="pl pl-ap",
                                  preload=f"assets/img/{SLUG}/hero.webp")


if __name__ == "__main__":
    P.write(SLUG, build()[1])
