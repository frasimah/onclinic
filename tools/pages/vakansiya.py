#!/usr/bin/env python3
"""Вакансия — детальная: макеты «Вакансия — детальная — 1920» (3885:10755) и «— 390 (mobile)» (3910:11920)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _extra as X  # noqa: E402
from _extra import B, R, S, e  # noqa: E402

SLUG = "vakansiya"

TAGS = [
    "Опыт от 6 лет",
    "Сменный график",
    "Полная или частичная занятость",
    "м. Арбатская / Смоленская",
]

SECTIONS = [
    ("Обязанности", [
        "Выполнение широкого спектра пластических операций в области лица (ринопластика, отопластика, эндоскопия лба, висков, блефаропластика) и тела (абдоминопластика, липофилинг, маммопластика, липосакция различных зон);",
        "Ведение приёма и обследование пациентов;",
        "Оказание квалифицированной медицинской помощи по специальности;",
        "Обеспечение своевременного и качественного оформления медицинской и иной документации в соответствии с установленными правилами и стандартами лечения.",
    ]),
    ("Требования", [
        "Высшее медицинское образование;",
        "Наличие действующего сертификата по специальности «Пластическая хирургия»;",
        "Опыт работы в должности от 6 лет, желательно в коммерческом медицинском центре или на платных услугах в государственных медицинских учреждениях;",
        "Сертификат по оториноларингологии приветствуется;",
        "Уверенный пользователь ПК.",
    ]),
    ("Условия", [
        "Современная аппаратура, все виды анестезиологического пособия, палата реанимации, трансфузиология, собственная КДЛ, круглосуточное дежурство анестезиолога;",
        "Полная или частичная занятость, оформление по ТК РФ;",
        "График работы сменный — обсуждается на собеседовании;",
        "Льготное медицинское обслуживание сотрудников и членов их семей;",
        "Работа в центре Москвы (м. Арбатская / Смоленская, 10 минут пешком).",
    ]),
]

SUMMARY = [
    ("Клиника", "ОН КЛИНИК на Новом Арбате"),
    ("Адрес", "Москва, ул. Большая Молчановка, д. 32, стр. 1"),
    ("Занятость", "Полная или частичная"),
    ("График", "Сменный, обсуждается"),
    ("Заработная плата", "По договорённости"),
    ("Отдел кадров", "8 (495) 186-48-54 (доб. 2580), 8 (910) 000-98-72"),
    ("Почта для резюме", "hr-arbat@onclinic.ru  ·  irina@onclinic.ru"),
]

OTHER = [
    ("ОН КЛИНИК на Новом Арбате  ·  Сменный график  ·  ТК РФ",
     "Операционная медицинская сестра в отделение пластической хирургии",
     "Высшее или среднее специальное образование, действующий сертификат «Операционное дело»."),
    ("ОН КЛИНИК на Новом Арбате  ·  График 2/2  ·  Полная занятость",
     "Администратор медицинского центра (Арбатская)",
     "Встреча пациентов, оформление медицинской документации, работа с программой записи."),
    ("Контакт-центр ОН КЛИНИК  ·  График 2/2  ·  Центр Москвы",
     "Оператор call-центра (входящие звонки)",
     "Приём входящих звонков, запись пациентов клиники и консультирование по расписанию врачей."),
]


def build():
    tags_html = "".join(f'<span class="ex-tag">{e(t)}</span>' for t in TAGS)
    head = f'''<section class="ex-vac-head wrap">
  {S.crumbs([("о центре", None), ("вакансии", R["vakansii"]), ("врач пластический хирург", None)])}
  <p class="ex-label">ВАКАНСИЯ  ·  ОН КЛИНИК НА НОВОМ АРБАТЕ</p>
  <h1 class="h1 js-reveal">Вакансия врача пластического хирурга</h1>
  <div class="ex-tags">{tags_html}</div>
</section>'''

    main_blocks = "".join(f'''<div>
      <h2 class="h3">{e(stitle)}</h2>
      <ul class="ex-bullets">{"".join(f"<li>{e(item)}</li>" for item in items)}</ul>
    </div>''' for stitle, items in SECTIONS)

    summary_rows = "".join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in SUMMARY)

    body = f'''<section class="ex-sec ex-sec--tight-top wrap">
  <div class="ex-vac-layout">
    <div class="ex-vac-main js-reveal">{main_blocks}</div>
    <aside class="ex-side-card js-reveal" style="--i:1">
      <div class="h4">Условия и контакты</div>
      <dl class="ex-side-dl">{summary_rows}</dl>
      <a class="btn btn--primary btn--block" href="#otklik">Откликнуться на вакансию</a>
    </aside>
  </div>
</section>'''

    apply_form = f'''<section class="ex-sec sec-line wrap" id="otklik">
  <div class="ex-apply js-reveal">
    <div class="ex-apply__head">
      <h2 class="h2">Откликнуться на вакансию</h2>
      <p class="bl">Заполните анкету или направьте резюме на адрес <a href="mailto:hr-arbat@onclinic.ru">hr-arbat@onclinic.ru</a> и <a href="mailto:irina@onclinic.ru">irina@onclinic.ru</a>.</p>
      <p class="b muted">Контактные лица отдела кадров: Найдина Светлана Юрьевна, Егорова Ольга Алексеевна · 8 (495) 186-48-54 (доб. 2580).</p>
    </div>
    <form class="ex-apply__form js-form" novalidate>
      <div class="ex-apply__grid2">
        <label class="rfield"><input name="name" type="text" placeholder="Ваше имя*" autocomplete="name" aria-label="Ваше имя" required></label>
        <label class="rfield"><input class="js-phone" name="phone" type="tel" placeholder="Ваш телефон*" autocomplete="tel" inputmode="tel" aria-label="Ваш телефон" required></label>
      </div>
      <div class="ex-apply__grid2">
        <label class="rfield"><input name="email" type="email" placeholder="Почта*" autocomplete="email" aria-label="Почта" required></label>
        <label class="ex-upload">
          <input class="js-file-input" type="file" name="resume" accept=".pdf,.doc,.docx">
          <span class="js-file-label" data-default-text="Прикрепить файл резюме (PDF, DOCX)">Прикрепить файл резюме (PDF, DOCX)</span>
        </label>
      </div>
      <label class="rfield"><textarea name="comment" placeholder="Комментарий (опыт работы, специализация, удобное время связи)" aria-label="Комментарий"></textarea></label>
      <label class="consent-check">
        <input class="js-consent" type="checkbox" name="consent" required>
        <span>Я даю согласие на{B.NB}<a href="{R["pacientam"]}">обработку персональных данных</a></span>
      </label>
      <div><button class="btn btn--primary" type="submit">Отправить заявку</button></div>
      <div class="form-note-wrap" aria-live="polite">
        <p class="b form-note form-note--ok js-form-ok" hidden>Заявка отправлена! Специалист отдела кадров свяжется с вами в ближайшее время.</p>
        <p class="b form-note form-note--err js-form-err" hidden>Проверьте обязательные поля, телефон и согласие на обработку персональных данных.</p>
      </div>
    </form>
  </div>
</section>'''

    other_cards = "".join(f'''<article class="ex-num-card js-reveal" style="--i:{i}">
      <div class="ex-num-card__num">{e(meta)}</div>
      <h3 class="h4 ex-num-card__title"><a href="{R["vakansiya"]}">{e(title)}</a></h3>
      <p class="b ex-num-card__desc">{e(desc)}</p>
      <div><a class="btn btn--micro" href="{R["vakansiya"]}">Подробнее</a></div>
    </article>''' for i, (meta, title, desc) in enumerate(OTHER))

    other_sec = f'''<section class="ex-sec sec-line wrap">
  <div class="ex-shead"><h2 class="h2 js-reveal">Другие вакансии</h2></div>
  <div class="ex-grid-3">{other_cards}</div>
</section>'''

    content = "\n".join([head, body, apply_form, other_sec])
    return f"{SLUG}.html", S.page(
        "Вакансия врача пластического хирурга — ОН КЛИНИК",
        content,
        css=X.CSS,
        js=X.JS,
        main_class="ex ex--vakansiya",
        desc="Вакансия врача пластического хирурга в ОН КЛИНИК на Новом Арбате: обязанности, требования, условия и форма отклика.",
    )


if __name__ == "__main__":
    X.save(build)
