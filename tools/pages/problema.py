#!/usr/bin/env python3
"""Проблема и решение — детальная: макеты «Проблема и решение — детальная — 1920» (3886:11142) и «— 390 (mobile)» (3911:12110)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _extra as X  # noqa: E402
from _extra import B, R, S, e  # noqa: E402

SLUG = "problema"

ANCHORS = [
    ("#vidy", "Виды"),
    ("#vidy", "Причины"),
    ("#metody", "Методы коррекции"),
    ("#sravnenie", "Сравнение"),
    ("#protivopokazaniya", "Противопоказания"),
    ("#mnenie", "Мнение врача"),
    ("#faq", "Вопрос-ответ"),
]

UTP = [
    ("Врачи международного уровня", "Квалифицированные врачи-косметологи и пластические хирурги"),
    ("Современное оборудование", "Сертифицированные аппаратные и инъекционные методики"),
    ("Безопасные препараты", "Оригинальные и сертифицированные филлеры"),
    ("Персональный подход", "Индивидуальные программы коррекции и омоложения"),
]

STATS = [
    ("~70%", "женщин и 50% мужчин к 35 годам отмечают выраженность носогубных складок"),
    ("65%", "пациентов выбирают контурную пластику филлерами как основной метод"),
    (">90%", "пациентов отмечают заметное улучшение контура после коррекции"),
]

METHODS = [
    ("Контурная пластика филлерами", "Восполнение объёма гиалуроновой кислотой или гидроксиапатитом кальция с немедленным результатом", R["kosmetologiya"]),
    ("Лазерное омоложение", "Фракционное обновление дермы и стимуляция выработки собственного коллагена", R["kosmetologiya"]),
    ("Нитевой лифтинг", "Перемещение и фиксация мягких тканей средней трети лица рассасывающимися нитями", R["plastika"]),
    ("Мезотерапия лица", "Курсовое укрепление и увлажнение кожи при начальных проявлениях складок", R["biorevitalizaciya"]),
    ("Миостимуляция и массаж", "Нормализация мышечного тонуса и профилактика углубления заломов", R["kosmetologiya"]),
]

TABLE_ROWS = [
    ("Контурная пластика", "Быстрый заметный результат за 1 визит", "9–18 месяцев", "1–3 дня"),
    ("Лазерное омоложение", "Улучшение качества и плотности кожи", "12–18 месяцев", "3–5 дней"),
    ("Нитевой лифтинг", "Выраженная подтяжка мягких тканей", "1,5–2 года", "5–7 дней"),
    ("Мезотерапия", "Глубокое питание и профилактика", "4–6 месяцев", "1 день"),
]

RELATED = [
    ("p2", "Пятна на коже", "Кожа"),
    ("p4", "Поплывший овал лица", "Лицо"),
    ("p3", "Гравитационный птоз", "Лицо"),
    ("p6", "Опущенные брови", "Лицо"),
]

FAQS = [
    ("Как быстро виден результат после коррекции носогубных складок филлерами?",
     "Первичный объём заметен сразу после процедуры, а окончательный результат оценивается через 10–14 дней после спадения лёгкого отёка."),
    ("В каком возрасте можно начинать профилактику и коррекцию складок?", None),
    ("Болезненна ли процедура введения филлеров?", None),
    ("Можно ли сочетать филлеры с лазерным омоложением или нитями?", None),
]


def build():
    chips = "".join(
        f'<a class="ex-chip{" is-on" if i == 0 else ""}" href="{href}">{e(lbl)}</a>'
        for i, (href, lbl) in enumerate(ANCHORS)
    )
    hero = f'''<section class="ex-prob-hero wrap">
  <div class="ex-prob-hero__left js-reveal">
    {S.crumbs([("проблемы и решения", R["problemy"]), ("носогубные складки", None)])}
    <p class="ex-label">ЛИЦО  ·  ОБНОВЛЕНО 2 СЕНТЯБРЯ 2026</p>
    <h1 class="h1">Носогубные складки: причины, стадии развития и способы устранения</h1>
    <div class="ex-chips track">{chips}</div>
  </div>
  <figure class="ex-prob-hero__photo js-reveal js-reveal--fade">
    <img src="/assets/img/problemy-i-resheniya/p1.webp" alt="Коррекция носогубных складок в ОН КЛИНИК" width="1160" height="647" fetchpriority="high">
  </figure>
</section>'''

    utp = f'''<section class="wrap ex-utp" aria-label="Преимущества клиники">
  {"".join(f'<div class="ex-utp__item"><div class="lbl">{e(t)}</div><p class="b muted">{e(d)}</p></div>' for t, d in UTP)}
</section>'''

    stats_html = "".join(f'''<div class="ex-stat-box">
      <div class="ex-stat-box__val">{e(v)}</div>
      <p class="b muted">{e(d)}</p>
    </div>''' for v, d in STATS)

    methods_html = "".join(f'''<div class="ex-method">
      <div class="ex-method__txt">
        <div class="h4">{e(t)}</div>
        <p class="b muted">{e(d)}</p>
      </div>
      <a class="btn btn--micro" href="{link}">Подробнее</a>
    </div>''' for t, d, link in METHODS)

    table_rows = "".join(f'''<tr>
      <td data-label="Метод"><strong>{e(m)}</strong></td>
      <td data-label="Преимущества">{e(adv)}</td>
      <td data-label="Срок эффекта">{e(dur)}</td>
      <td data-label="Реабилитация">{e(reh)}</td>
    </tr>''' for m, adv, dur, reh in TABLE_ROWS)

    rel_html = "".join(f'''<a class="ex-rel-item" href="{R["problema"]}">
      <span class="ex-rel-item__img"><img src="/assets/img/problemy-i-resheniya/{img}.webp" alt="" width="112" height="63" loading="lazy"></span>
      <span class="ex-rel-item__txt"><span class="lbl">{e(t)}</span><span class="b muted">{e(z)}</span></span>
    </a>''' for img, t, z in RELATED)

    main_col = f'''<section class="ex-sec ex-sec--tight-top wrap">
  <div class="ex-art-grid">
    <div class="ex-art-main">
      <p class="bl">Носогубные складки — линии, которые пролегают от крыльев носа к уголкам рта и с возрастом постепенно углубляются, придавая лицу уставший и серьёзный вид. Эти складки появляются в результате снижения уровня коллагена и эластина, а также постоянного воздействия гравитации и внешних факторов.</p>
      <div class="ex-stats-row">{stats_html}</div>
      <div id="vidy">
        <h2 class="h3">Виды и причины формирования</h2>
        <p class="bl muted" style="margin-top: 12px;">Выделяют мимические, возрастные и гравитационные носогубные складки. По глубине и геометрии различают штрих-складку, Gap-складку, глубокую и полулунную формы, а также комбинированные варианты. Основные причины — активная мимика, снижение синтеза коллагена, фотостарение и ослабление связочного аппарата средней трети лица.</p>
      </div>
      <div id="metody">
        <h2 class="h3" style="margin-bottom: 16px;">Современные методы коррекции в ОН КЛИНИК</h2>
        <div class="ex-methods">{methods_html}</div>
      </div>
      <div id="sravnenie">
        <h2 class="h3" style="margin-bottom: 16px;">Сравнение методик коррекции</h2>
        <table class="ex-table">
          <thead><tr><th>Метод</th><th>Преимущества</th><th>Срок эффекта</th><th>Реабилитация</th></tr></thead>
          <tbody>{table_rows}</tbody>
        </table>
      </div>
      <div id="protivopokazaniya">
        <h2 class="h3" style="margin-bottom: 16px;">Противопоказания</h2>
        <div class="ex-contra">
          <div class="ex-contra__box">
            <div class="h4">Абсолютные</div>
            <p class="b muted">Аутоиммунные заболевания, нарушения свёртываемости крови, онкологические процессы, индивидуальная непереносимость компонентов препарата.</p>
          </div>
          <div class="ex-contra__box">
            <div class="h4">Относительные</div>
            <p class="b muted">Беременность и период лактации, острые воспалительные процессы или высыпания в зоне коррекции, обострение хронических заболеваний.</p>
          </div>
        </div>
      </div>
      <div class="ex-opinion" id="mnenie">
        <div class="ex-opinion__photo">
          <img src="/assets/img/problema/doctor.webp" alt="Врач клиники ОН КЛИНИК" width="800" height="504" loading="lazy">
        </div>
        <div class="ex-opinion__body">
          <p class="ex-label">МНЕНИЕ ВРАЧА</p>
          <p class="bl">«Выбор метода зависит от причины образования складки: при потере объёма достаточно деликатного заполнения филлером, а при гравитационном смещении тканей лучше сочетать лифтинговые методики с укреплением кожи.»</p>
          <p class="b muted">Братилова Анастасия Викторовна — ведущий дерматовенеролог, косметолог, трихолог</p>
          <a class="btn btn--micro" href="{R["vrach"]}">О враче</a>
        </div>
      </div>
    </div>
    <aside class="ex-art-main" style="gap: 24px;">
      <div class="ex-rel-list">
        <h2 class="h4" style="margin-bottom: 4px;">Проблемы и решения</h2>
        {rel_html}
      </div>
      <div class="ex-book-card">
        <div class="h4">Подберём оптимальный метод коррекции</div>
        <p class="b muted">На очной консультации врач оценит глубину складок и составит персональный план лечения.</p>
        <a class="btn btn--primary btn--block" href="#zapis">Записаться на приём</a>
      </div>
    </aside>
  </div>
</section>'''

    faq_items = []
    for i, (q, ans) in enumerate(FAQS, 1):
        if ans is not None:
            faq_items.append(f'''<div class="ex-faq__item is-open js-faq-item">
        <h3><button class="ex-faq__btn js-faq-btn" type="button" aria-expanded="true" aria-controls="pfaq-{i}"><span class="h4">{e(q)}</span><span class="ex-faq__ico" aria-hidden="true"></span></button></h3>
        <div class="ex-faq__panel" id="pfaq-{i}"><div><p class="b ex-faq__ans">{e(ans)}</p></div></div>
      </div>''')
        else:
            faq_items.append(f'''<div class="ex-faq__item js-faq-item">
        <h3><button class="ex-faq__btn js-faq-btn" type="button" aria-expanded="false" aria-controls="pfaq-{i}"><span class="h4">{e(q)}</span><span class="ex-faq__ico" aria-hidden="true"></span></button></h3>
        <div class="ex-faq__panel" id="pfaq-{i}"><div><p class="b ex-faq__ans">Подробный ответ врача-косметолога зависит от индивидуальных показаний и определяется на очной консультации в ОН КЛИНИК.</p></div></div>
      </div>''')

    faq_sec = f'''<section class="ex-sec sec-line wrap" id="faq">
  <div class="ex-shead"><h2 class="h2 js-reveal">Часто задаваемые вопросы</h2></div>
  <div class="ex-faq">{"".join(faq_items)}</div>
</section>'''

    content = "\n".join([hero, utp, main_col, faq_sec, B.cta()])
    return f"{SLUG}.html", S.page(
        "Носогубные складки: причины, стадии развития и способы устранения — ОН КЛИНИК",
        content,
        css=X.CSS,
        js=X.JS,
        main_class="ex ex--problema",
        desc="Носогубные складки: причины появления, современные методы коррекции, сравнение методик и ответы врачей ОН КЛИНИК.",
    )


if __name__ == "__main__":
    X.save(build)
