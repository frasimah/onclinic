#!/usr/bin/env python3
"""«Администрация» — макеты «Администрация» (1608:2) и «Администрация — 390 (mobile)» (3558:25407).
Тексты — дословно из макета. Собрать: python3 tools/pages/administraciya.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build as B  # noqa: E402
import layout as S  # noqa: E402
from build import e  # noqa: E402
from routes import R  # noqa: E402

SLUG = "administraciya"
IMG = "/assets/img/administraciya"

LEAD = "ОН КЛИНИК — это высшие стандарты лечения, диагностики и обслуживания пациентов. У нас работает сплоченная команда высококлассных медиков, врачей высшей медицинской категории, профессоров и кандидатов наук, специалистов с многолетним стажем, которые уже оказали помощь 1000 пациентов из России и ближнего зарубежья."
BOSS = ("nekrasova", "Клинику возглавяет заслуженный врач", "Некрасова Ирина Евгеньевна",
        "Генеральный директор ООО «Он Клиник люкс», ООО «Он Клиник бейби», «Он Клиник Арбат», «Он Клиник Таганка», Директор ООО «Здоровье люкс»")
TEAM = [
    ("lysenko", "Лысенко Наталия Владимировна", "Главный врач, главный акушер-гинеколог, врач высшей категории, гинеколог-эндокринолог, специалист по эстетической гинекологии"),
    ("eremenko", "Еременко Валерий Сергеевич", "Пластический хирург широкого профиля, кандидат медицинских наук, заведующий отделением пластической хирургии"),
    ("ponomareva", "Пономарева Алла Васильевна", "Главный врач, ведущий гастроэнтеролог, врач высшей категории"),
    ("vasileva", "Васильева (Артюхова) Марина Юрьевна", "Координатор направления пластической хирургии и косметологии"),
]


def photo():
    return f'<div class="adm-photo js-reveal js-reveal--fade"><img src="{IMG}/hero.webp" alt="" width="885" height="597" fetchpriority="high"></div>'


def boss():
    img, intro, name, role = BOSS
    return f'''<section class="adm-boss-sec wrap">
  <article class="adm-boss js-reveal">
    <div class="adm-boss__photo"><img src="{IMG}/{img}.webp" alt="{e(name)}" loading="lazy" width="386" height="464"></div>
    <div class="adm-boss__body">
      <div class="adm-boss__text">
        <h2 class="adm-boss__title"><span class="h4">{e(intro)}</span> <span class="h2">{e(name)}</span></h2>
        <p class="b adm-boss__role">{e(role)}</p>
      </div>
      <a class="btn btn--secondary adm-btn" href="{R['vrach']}">Подробнее</a>
    </div>
  </article>
</section>'''


def team():
    cards = "".join(f'''<article class="pcard js-reveal" style="--i:{i % 2}">
      <div class="pcard__photo"><img src="{IMG}/{img}.webp" alt="{e(name)}" loading="lazy" width="300" height="360"></div>
      <div class="pcard__body">
        <div class="pcard__text"><h3 class="h4">{e(name)}</h3><p class="b">{e(role)}</p></div>
        <a class="btn btn--secondary adm-btn" href="{R['vrach']}">Подробнее</a>
      </div>
    </article>''' for i, (img, name, role) in enumerate(TEAM))
    return f'<section class="adm-team wrap">{cards}</section>'


def build():
    content = "\n".join([
        S.phead("Администрация", [("администрация", None)], lead=LEAD, extra=photo()),
        boss(),
        team(),
        B.cta(),
        B.addresses(),
    ])
    return f"{SLUG}.html", S.page("Администрация — ОН КЛИНИК", content, css=["css/people.css"], main_class="people adm",
                                  desc="Тестовая страница ОН КЛИНИК: администрация.", preload=f"{IMG}/hero.webp")


if __name__ == "__main__":
    name, html = build()
    (Path(__file__).resolve().parent.parent.parent / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
