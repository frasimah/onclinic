#!/usr/bin/env python3
"""Вакансии — макеты «Вакансии — 1920» (3885:10474) и «Вакансии — 390 (mobile)» (3910:11658)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _extra as X  # noqa: E402
from _extra import B, R, S, e  # noqa: E402

SLUG = "vakansii"

BENEFITS = [
    ("01", "Достойная заработная плата", "Достойную заработную плату и стабильные выплаты 2 раза в месяц."),
    ("02", "Современное оснащение", "Оснащённые по последнему слову техники рабочие места и операционные."),
    ("03", "Льготное обслуживание", "Льготное медицинское обслуживание для работников ОН КЛИНИК и членов их семей (скидка до 50%)."),
    ("04", "Повышение квалификации", "Участие в профессиональных мероприятиях, конкурсах, повышение квалификации на специализированных курсах."),
    ("05", "Обучение и карьерный рост", "Обучение, развитие компетенций и реальные возможности для карьерного роста."),
    ("06", "Корпоративные мероприятия", "Участие в корпоративных мероприятиях, которые организуются для коллектива ОН КЛИНИК."),
]

SPECS = [
    ("all", "Все специализации"),
    ("doctors", "Врачи"),
    ("nursing", "Средний медицинский персонал"),
    ("operators", "Операторы"),
    ("managers", "Руководители"),
    ("other", "Прочий персонал"),
]

CLINICS = [
    ("all", "Все клиники"),
    ("arbat", "ОН КЛИНИК на Новом Арбате"),
    ("cvet", "ОН КЛИНИК на Цветном бульваре"),
    ("cc", "Контакт-центр ОН КЛИНИК"),
    ("kdl", "КДЛ ОН КЛИНИК"),
]

VACANCIES = [
    ("doctors", "arbat", "Врач пластический хирург (Арбатская)",
     "ОН КЛИНИК на Новом Арбате  ·  Сменный график  ·  Полная или частичная занятость  ·  Опыт от 6 лет", "По договорённости"),
    ("nursing", "arbat", "Операционная медицинская сестра в отделение пластической хирургии (Арбатская)",
     "ОН КЛИНИК на Новом Арбате  ·  Оформление по ТК РФ  ·  Сертификат «Операционное дело»", "По договорённости"),
    ("other", "arbat", "Администратор медицинского центра (Арбатская)",
     "ОН КЛИНИК на Новом Арбате  ·  График 2/2  ·  Полная занятость", "По договорённости"),
    ("other", "cvet", "Администратор медицинского центра (Цветной б-р)",
     "ОН КЛИНИК на Цветном бульваре  ·  График 2/2  ·  Полная занятость", "По договорённости"),
    ("doctors", "arbat", "Врач оториноларинголог (оперирующий) (Арбатская)",
     "ОН КЛИНИК на Новом Арбате  ·  Операционная и амбулаторный приём", "По договорённости"),
    ("doctors", "cvet", "Врач ультразвуковой диагностики (Цветной б-р)",
     "ОН КЛИНИК на Цветном бульваре  ·  Сменный график  ·  Сертификат УЗД", "По договорённости"),
    ("nursing", "cvet", "Медицинская сестра / медицинский брат процедурного кабинета (Цветной б-р)",
     "ОН КЛИНИК на Цветном бульваре  ·  График 2/2  ·  Стаж от 1 года", "По договорённости"),
    ("operators", "cc", "Оператор call-центра (входящие звонки)",
     "Контакт-центр ОН КЛИНИК  ·  График 2/2  ·  Работа в центре Москвы", "По договорённости"),
]


def build():
    intro = f'''<section class="ex-intro wrap">
  {S.crumbs([("о центре", None), ("вакансии", None)])}
  <div class="ex-intro__row">
    <div class="ex-intro__text js-reveal">
      <h1 class="h1">Вакансии</h1>
      <p class="bl ex-intro__lead">ОН КЛИНИК — это передовой медицинский центр, объединивший замечательный коллектив единомышленников, профессионалов своего дела, ставящих на первый план заботу о пациентах и саморазвитие. Хотите стать частью нашей команды? Мы приглашаем на работу специалистов — знатоков в своей области медицины, владеющих современными технологиями и методиками эстетической медицины.</p>
      <p class="b ex-intro__sub">Медицинский центр работает в Москве с 1993 года: более 30 лет опыта, собственные операционные, палата реанимации и клинико-диагностическая лаборатория.</p>
    </div>
    <figure class="ex-intro__photo js-reveal js-reveal--fade">
      <img src="/assets/img/vakansii/hero.webp" alt="Стойка ресепшн и администратор ОН КЛИНИК" width="1200" height="800" fetchpriority="high">
    </figure>
  </div>
</section>'''

    ben_cards = "".join(f'''<div class="ex-num-card js-reveal" style="--i:{i % 3}">
      <div class="ex-num-card__num">{e(num)}</div>
      <div class="h4 ex-num-card__title">{e(title)}</div>
      <p class="b ex-num-card__desc">{e(desc)}</p>
    </div>''' for i, (num, title, desc) in enumerate(BENEFITS))

    benefits = f'''<section class="ex-sec sec-line wrap">
  <div class="ex-shead"><h2 class="h2 js-reveal">Все наши сотрудники получают</h2></div>
  <div class="ex-grid-3">{ben_cards}</div>
</section>'''

    spec_chips = "".join(
        f'<button class="ex-chip js-vac-spec{" is-on" if i == 0 else ""}" type="button" data-vac-spec="{k}" aria-pressed="{"true" if i == 0 else "false"}">{e(lbl)}</button>'
        for i, (k, lbl) in enumerate(SPECS)
    )
    clinic_chips = "".join(
        f'<button class="ex-chip js-vac-clinic{" is-on" if i == 0 else ""}" type="button" data-vac-clinic="{k}" aria-pressed="{"true" if i == 0 else "false"}">{e(lbl)}</button>'
        for i, (k, lbl) in enumerate(CLINICS)
    )

    vac_rows = "".join(f'''<article class="ex-vac-row js-vac-item" data-spec="{sp}" data-clinic="{cl}">
      <div class="ex-vac-row__info">
        <h3 class="h4 ex-vac-row__title"><a href="{R["vakansiya"]}">{e(title)}</a></h3>
        <p class="b muted">{e(meta)}</p>
      </div>
      <div class="ex-vac-row__act">
        <span class="ex-vac-row__sal">{e(sal)}</span>
        <a class="btn btn--micro" href="{R["vakansiya"]}">Подробнее</a>
      </div>
    </article>''' for sp, cl, title, meta, sal in VACANCIES)

    vac_sec = f'''<section class="ex-sec sec-line wrap">
  <div class="ex-shead"><h2 class="h2 js-reveal">Текущие вакансии</h2></div>
  <div class="ex-filters">
    <div class="ex-chips track" role="group" aria-label="Фильтр по специализации">{spec_chips}</div>
    <div class="ex-chips track" role="group" aria-label="Фильтр по клинике">{clinic_chips}</div>
  </div>
  <div class="ex-vac-list">{vac_rows}</div>
  <p class="b ex-empty js-vac-empty" hidden>По выбранным фильтрам открытых вакансий не найдено. Попробуйте сбросить специализацию или клинику.</p>
  <div class="ex-more">
    <button class="btn btn--secondary js-load-more" type="button">Показать ещё</button>
    <p class="b muted js-more-note" hidden>Показаны все 8 открытых вакансий клиники.</p>
  </div>
</section>'''

    hr = '''<section class="ex-sec ex-sec--tight-top wrap">
  <div class="ex-hr js-reveal">
    <div class="ex-hr__left">
      <h2 class="h3">Заинтересовали вакансии? Звоните и приходите на собеседование</h2>
      <p class="bl">Отдел кадров: Найдина Светлана Юрьевна, Егорова Ольга Алексеевна. Подробно расскажем об условиях работы и ответим на вопросы.</p>
    </div>
    <div class="ex-hr__right">
      <a class="ex-hr__phone" href="tel:+74951864854">+7 495 186-48-54 (доб. 2580)</a>
      <p class="b muted">Пн – Вс: 9:00 – 21:00  ·  <a href="tel:+79100009872">8 (910) 000-98-72</a></p>
      <p class="b ex-hr__links"><a href="mailto:kadr@onclinic.ru">kadr@onclinic.ru</a>  ·  <a href="mailto:hr-arbat@onclinic.ru">hr-arbat@onclinic.ru</a></p>
    </div>
  </div>
</section>'''

    content = "\n".join([intro, benefits, vac_sec, hr])
    return f"{SLUG}.html", S.page(
        "Вакансии — ОН КЛИНИК",
        content,
        css=X.CSS,
        js=X.JS,
        main_class="ex ex--vakansii",
        desc="Вакансии медицинского центра ОН КЛИНИК в Москве: врачи, средний медицинский персонал, администраторы и операторы.",
    )


if __name__ == "__main__":
    X.save(build)
