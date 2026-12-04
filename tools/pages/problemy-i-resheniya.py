#!/usr/bin/env python3
"""Проблемы и решения — макеты «Проблемы и решения — 1920» (3885:11274) и «— 390 (mobile)» (3911:11847)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _extra as X  # noqa: E402
from _extra import B, R, S, e  # noqa: E402

SLUG = "problemy-i-resheniya"

ZONES = ["Все", "Лицо", "Кожа", "Нос", "Грудь", "Живот", "Шея", "Волосы", "Голова", "Руки", "Ноги"]

PROBLEMS = [
    ("p1", "Лицо", "Носогубные складки: причины, стадии развития и способы устранения",
     "Складки пролегают от крыльев носа к уголкам рта и с возрастом углубляются. Разбираем методы коррекции: от филлеров до аппаратного лифтинга."),
    ("p2", "Кожа", "Пятна на коже",
     "Пигментные и сосудистые образования могут появляться из-за фотостарения и внутренних изменений. Современная диагностика и лазерное удаление."),
    ("p3", "Лицо", "Гравитационный птоз",
     "Опущение мягких тканей лица и изменение чёткости овала под действием силы тяжести и снижения коллагена."),
    ("p4", "Лицо", "Поплывший овал лица",
     "Как вернуть чёткий контур нижней трети лица с помощью SMAS-лифтинга, нитевых технологий и хирургической подтяжки."),
    ("p5", "Лицо", "Обвисшие щёки (брыли)",
     "Причины формирования брылей и комплексные протоколы их устранения без эффекта перетяжки."),
    ("p6", "Лицо", "Опущенные брови",
     "Эндоскопический лифтинг лба, височная подтяжка и ботулинотерапия для открытого и естественного взгляда."),
    ("p7", "Грудь", "Асимметрия груди",
     "Врождённые и приобретённые различия объёма и формы молочных желёз: показания и варианты маммопластики."),
    ("p8", "Ноги", "Ложное или истинное искривление ног",
     "Коррекция контуров голеней методом липофилинга и круропластики с учётом анатомии."),
    ("p9", "Живот", "Большой живот",
     "Диастаз, избыток кожи и подкожной клетчатки: показания к абдоминопластике и липосакции."),
]


def build():
    chips_html = "".join(
        f'<button class="ex-chip js-prob-zone{" is-on" if i == 0 else ""}" type="button" data-prob-zone="{"all" if i == 0 else e(z)}" aria-pressed="{"true" if i == 0 else "false"}">{e(z)}</button>'
        for i, z in enumerate(ZONES)
    )
    extra = f'''<div class="ex-filters" style="margin-top: clamp(20px, 2vw, 32px); margin-bottom: 0;">
  <label class="ex-search">
    <svg viewBox="0 0 18 18" aria-hidden="true"><circle cx="7.5" cy="7.5" r="6.5" fill="none" stroke="currentColor"/><path d="m12.5 12.5 5 5" stroke="currentColor"/></svg>
    <input class="js-prob-search" type="search" placeholder="Поиск по проблемам и зонам" aria-label="Поиск по проблемам и зонам">
  </label>
  <div class="ex-chips track" role="group" aria-label="Фильтр по зонам">{chips_html}</div>
</div>'''

    head = S.phead(
        "Проблемы и решения",
        [("проблемы и решения", None)],
        lead="Эстетические и дерматологические задачи по зонам лица и тела: причины появления, диагностика и современные методы коррекции в ОН КЛИНИК.",
        extra=extra,
    )

    cards = "".join(f'''<article class="ex-prob-card js-prob-card js-reveal" data-zone="{e(zone)}" style="--i:{i % 3}">
      <a class="ex-prob-card__photo" href="{R["problema"]}" tabindex="-1" aria-hidden="true">
        <img src="/assets/img/problemy-i-resheniya/{img}.webp" alt="" loading="lazy" width="1160" height="647">
      </a>
      <div class="ex-prob-card__body">
        <span class="ex-tag">{e(zone)}</span>
        <h2 class="h4 ex-prob-card__title"><a href="{R["problema"]}">{e(title)}</a></h2>
        <p class="b ex-prob-card__desc">{e(desc)}</p>
        <a class="btn btn--micro" href="{R["problema"]}">Читать статью</a>
      </div>
    </article>''' for i, (img, zone, title, desc) in enumerate(PROBLEMS))

    catalog = f'''<section class="ex-sec ex-sec--tight-top wrap">
  <div class="ex-prob-grid">{cards}</div>
  <p class="b ex-empty js-prob-empty" hidden>По вашему запросу статьи не найдены. Попробуйте изменить зону или текст поиска.</p>
  <div class="ex-more">
    <button class="btn btn--secondary js-load-more" type="button">Показать ещё</button>
    <p class="b muted js-more-note" hidden>Показаны все доступные статьи каталога «Проблемы и решения».</p>
  </div>
</section>'''

    content = "\n".join([head, catalog, B.cta()])
    return f"{SLUG}.html", S.page(
        "Проблемы и решения — ОН КЛИНИК",
        content,
        css=X.CSS,
        js=X.JS,
        main_class="ex ex--problemy",
        desc="Справочник эстетических проблем лица, кожи и тела с современными методами коррекции в ОН КЛИНИК.",
    )


if __name__ == "__main__":
    X.save(build)
