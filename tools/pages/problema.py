#!/usr/bin/env python3
"""Страница «Проблема и решение — детальная» (Носогубные складки).
Макеты: «Проблема и решение — детальная — 1920» (4175:13267) и «— 390 (mobile)» (4175:13646) на Ready concept.
Собрать: python3 tools/pages/problema.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build as B  # noqa: E402
import layout as S  # noqa: E402
from build import NB, e, snav  # noqa: E402
from routes import R  # noqa: E402

SLUG = "problema"
IMG = "/assets/img/svc"

TOC = [
    ("prichiny", "Причины и стадии"),
    ("statistika", "Статистика"),
    ("uslugi", "Услуги"),
    ("keisy", "Примеры работ"),
    ("vopros-otvet", "Вопрос-ответ"),
    ("pochemu-my", "Почему выбирают нас"),
    ("vrachi", "Врачи и отзывы"),
]

STAGES = [
    "I стадия: поверхностные мимические заломы, заметные только при улыбке",
    "II стадия: устойчивые линии средней глубины, сохраняющиеся в состоянии покоя",
    "III стадия: выраженные складки на фоне птоза тканей средней трети лица",
    "Гиперактивность мимических мышц и анатомические особенности скуловой зоны",
    "Возрастное снижение выработки коллагена, эластина и гиалуроновой кислоты",
    "Фотостарение, резкое снижение веса, дефицит сна и хронический стресс",
]

STATS = [
    ("~70%", "пациентов отмечают углубление носогубных складок после 30–35 лет"),
    ("15–30", "минут занимает процедура контурной коррекции в клинике"),
    ("до 18 мес.", "сохраняется эстетический результат после введения филлера"),
    ("94%", "пациентов довольны естественным результатом и сохранением мимики"),
]

SERVICES = [
    ("Контурная пластика носогубных складок, 1 мл", f"от 16{NB}500{NB}₽", None, R["biorevitalizaciya"]),
    ("Нитевой лифтинг средней трети лица", f"от 38{NB}000{NB}₽", None, R["kosmetologiya"]),
    ("Коррекция препаратом Belotero / Juvederm со скидкой 20%", f"19{NB}600{NB}₽", f"24{NB}500{NB}₽", R["biorevitalizaciya"]),
    ("Лазерное фракционное омоложение носогубного треугольника", f"14{NB}900{NB}₽", f"18{NB}600{NB}₽", R["kosmetologiya"]),
    ("Биоревитализация и глубокое увлажнение дермы", f"от 12{NB}000{NB}₽", None, R["biorevitalizaciya"]),
    ("Консультация врача-косметолога и диагностика кожи", "бесплатно", None, R["kosmetologiya"]),
]

FAQ = [
    ("С какого возраста можно корректировать носогубные складки?",
     "Коррекция проводится по показаниям с 18 лет. Чаще всего пациенты обращаются в 28–35 лет, когда мимические заломы начинают сохраняться в состоянии покоя."),
    ("Болезненна ли контурная пластика филлерами?",
     "Процедура проходит комфортно: перед введением препарата наносится аппликационная анестезия, а современные филлеры дополнительно содержат лидокаин."),
    ("Сколько держится эффект и нужна ли реабилитация?",
     "Эффект сохраняется в среднем от 10 до 18 месяцев в зависимости от плотности препарата и активности мимики. К привычному ритму можно вернуться в тот же день."),
    ("Что лучше при глубоких складках — филлеры или нитевой лифтинг?",
     "Выбор зависит от причины залома. При дефиците объёма эффективны филлеры, при выраженном смещении мягких тканей — аппаратный или нитевой лифтинг. Часто лучший результат даёт их сочетание."),
]

OTHER_PROBLEMS = [
    ("p2", "Кожа", "Пятна на коже",
     "Пигментные и сосудистые образования могут появляться из-за фотостарения и внутренних изменений. Современная диагностика и лазерное удаление."),
    ("p3", "Лицо", "Гравитационный птоз",
     "Опущение мягких тканей лица и изменение чёткости овала под действием силы тяжести и снижения коллагена."),
    ("p4", "Лицо", "Поплывший овал лица",
     "Как вернуть чёткий контур нижней трети лица с помощью SMAS-лифтинга, нитевых технологий и хирургической подтяжки."),
]


def hero():
    promos = [
        ("promo1", "Биоревитализация и мезотерапия", "<b>со скидкой 20%</b>"),
        ("promo2", "Приём косметолога", "<b>бесплатно</b> для первичных пациентов"),
        ("promo1", "Курс от 3 процедур", "<b>подарок</b> — диагностика кожи"),
    ]
    items = "".join(
        f'<a class="promo__item" href="{R["novost"]}"><img src="{IMG}/{p}.webp" alt="" width="80" height="100"><span>{e(a)}<br>{b}</span></a>'
        for p, a, b in promos
    )
    trail = [("проблемы и решения", R["problemy"]), ("носогубные складки", None)]
    crumbs_desk = S.render_crumbs(trail, nav_class="crumbs rise")
    crumbs_mob = S.render_crumbs(trail, nav_class="crumbs-m")
    return f'''{crumbs_mob}
<div class="hero-band">
<section class="hero hero--svc">
  <div class="hero__media">
    <picture>
      <source media="(min-width: 768px)" srcset="{IMG}/hero-1440.webp 1440w, {IMG}/hero.webp 2400w" sizes="100vw">
      <img src="{IMG}/hero-m.webp" alt="Носогубные складки — коррекция в ОН КЛИНИК" width="2400" height="1300" fetchpriority="high">
    </picture>
  </div>
  <div class="hero__shade"></div>
  <div class="hero__inner wrap">
    <div class="hero__text">
      {crumbs_desk}
      <h1 class="h1 hero__title"><span class="ln"><span style="--i:1">Носогубные складки</span></span></h1>
      <p class="bl hero__sub rise" style="--i:2">Причины появления, стадии выраженности и современные способы коррекции в ОН КЛИНИК: от контурной пластики до аппаратного и нитевого лифтинга.</p>
      <a class="btn btn--primary hero__cta rise" style="--i:3" href="#zapis">Записаться на консультацию</a>
    </div>
  </div>
</section>
<div class="promo rise js-carousel" style="--i:5">
  <div class="promo__head"><h2 class="h4">Акции</h2>{snav("Акции")}</div>
  <div class="promo__list track js-track">{items}</div>
</div>
</div>'''


def island():
    items = "".join(f'<li><a class="js-toc" href="#{i}" data-toc="{i}">{e(t)}</a></li>' for i, t in TOC)
    return f'''<div class="island js-island">
  <div class="island__in">
    <button class="island__btn" type="button" aria-expanded="false" aria-controls="island-list">
      <span class="island__cur js-island-cur">{e(TOC[0][1])}</span><span class="island__n js-island-n">1/{len(TOC)}</span>{B.CHEV}
    </button>
    <ul class="island__list" id="island-list">{items}</ul>
  </div>
</div>'''


def intro():
    toc = "".join(f'<li><a class="js-toc{" is-on" if not idx else ""}" href="#{i}" data-toc="{i}">{e(t)}</a></li>'
                  for idx, (i, t) in enumerate(TOC))
    return f'''<section class="intro sec-line js-spy" id="o-probleme">
  <nav class="intro__toc" aria-label="Содержание страницы"><ul>{toc}</ul></nav>
  <p class="h3 intro__lead js-reveal">Носогубные складки — это продольные борозды от крыльев носа к уголкам рта, которые возникают из-за активной мимики, снижения синтеза коллагена, перераспределения жировых пакетов и потери тонуса связочного аппарата. На очной консультации врач-косметолог оценивает глубину заломов, тип старения и состояние кожи, чтобы подобрать щадящий и предсказуемый план коррекции без эффекта гиперкоррекции.</p>
</section>'''


def stages():
    li = "".join(f'<li class="h4 js-reveal" style="--i:{i % 3}">{e(t)}</li>' for i, t in enumerate(STAGES))
    return f'''<section class="sec-line js-spy" id="prichiny">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Причины и стадии развития</h2></div>
  <ul class="ind wrap">{li}</ul>
</section>'''


def spoiler_text(sec_id, title, col1_html, col2_html):
    return f'''<section class="sec-line pr-editorial"{f' id="{sec_id}"' if sec_id else ""}>
  <div class="sec-head wrap"><h2 class="h2 js-reveal">{e(title)}</h2></div>
  <div class="wrap pr-spoiler js-spoiler">
    <div class="pr-spoiler__body">
      <div class="pr-cols">
        <div class="pr-col">{col1_html}</div>
        <div class="pr-col">{col2_html}</div>
      </div>
      <div class="pr-spoiler__fade" aria-hidden="true"></div>
    </div>
    <button class="pr-spoiler__btn js-spoiler-btn" type="button" aria-expanded="false">
      <span class="js-spoiler-lbl">Читать больше</span>{B.CHEV}
    </button>
  </div>
</section>'''


def text_causes():
    c1 = (
        '<p class="bl">Носогубные складки начинают формироваться задолго до появления глубоких возрастных морщин. '
        'Уже после 25–30 лет постепенно снижается выработка собственного коллагена, эластина и гиалуроновой кислоты, '
        'из-за чего кожа в области перехода от крыльев носа к уголкам рта теряет прежнюю упругость и хуже сопротивляется постоянной мимической нагрузке.</p>'
        '<p class="bl">Существенную роль играет анатомия средней трети лица: глубина залегания и тонус мышц, поднимающих верхнюю губу, '
        'а также распределение поверхностных и глубоких жировых пакетов. При смещении объёмов вниз мягкие ткани начинают нависать над фиксированной носогубной связкой, формируя заметную тень и рельефный залом даже в покое.</p>'
    )
    c2 = (
        '<p class="bl">На раннем этапе достаточно щадящей профилактики — восстановления гидробаланса кожи и укрепления дермального каркаса '
        'до того, как залом зафиксируется в глубоких слоях. Попытка решить проблему только заполнением складки без учёта состояния скуловой зоны нередко перегружает нижнюю треть лица и выглядит неестественно.</p>'
        '<p class="bl">У пациентов с деформационным, усталым и мелкоморщинистым типом старения одни и те же складки имеют разную природу. '
        'Поэтому эффективная коррекция строится индивидуально: врач устраняет первопричину — укрепляет связки, восполняет утраченный объём скул или мягко заполняет поверхностную борозду.</p>'
    )
    return spoiler_text(None, "Почему появляются носогубные складки", c1, c2)


def stats():
    items = "".join(
        f'<div class="course__item js-reveal" style="--i:{i}"><span class="course__num pr-stat-num">{e(n)}</span><p class="bl">{e(t)}</p></div>'
        for i, (n, t) in enumerate(STATS)
    )
    return f'''<section class="sec-line js-spy" id="statistika">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Статистика</h2></div>
  <div class="course pr-stats wrap">{items}</div>
</section>'''


def text_method():
    c1 = (
        '<h3 class="h4 pr-col__title">Диагностика на приёме</h3>'
        '<p class="bl">На первичной консультации врач-косметолог оценивает анатомию средней трети лица, выраженность мимики и качество кожных покровов, чтобы определить причину залома:</p>'
        '<ul class="pr-bullets bl">'
        '<li>оценка глубины и протяжённости носогубной складки в состоянии покоя и при активной мимике;</li>'
        '<li>анализ состояния связочного аппарата и выраженности скуловой опоры мягких тканей;</li>'
        '<li>определение толщины, плотности и степени увлажнённости кожи для выбора безопасной глубины работы.</li>'
        '</ul>'
    )
    c2 = (
        '<h3 class="h4 pr-col__title">Комбинированный подход</h3>'
        '<p class="bl">Выбор протокола зависит от стадии изменений и преобладающего типа старения. При ранних и средневыраженных заломах базовым методом остаётся контурная пластика препаратами гиалуроновой кислоты, которая мягко восполняет объём и выравнивает рельеф кожи без перегрузки средней трети лица.</p>'
        '<p class="bl">Если на первый план выходит снижение тонуса дермы и ослабление связочного аппарата, к инъекциям подключают аппаратный SMAS- или RF-лифтинг. При выраженном гравитационном птозе оптимальный и длительный результат обеспечивает нитевой лифтинг или хирургическая подтяжка средней зоны лица — план всегда подбирается индивидуально после очного осмотра.</p>'
    )
    return spoiler_text(None, "Как врач подбирает метод коррекции", c1, c2)


def services():
    items = "".join(f'''<li class="pr-srv__item js-reveal" style="--i:{i % 2}">
      <h3 class="h4 pr-srv__name">{e(name)}</h3>
      <div class="pr-srv__foot">
        <p class="pr-srv__price"><span class="h3{" pr-srv__sale" if old else ""}">{price}</span>{f'<s class="bl muted">{old}</s>' if old else ''}</p>
        <a class="btn btn--secondary pr-srv__btn" href="{href}">Подробнее</a>
      </div>
    </li>''' for i, (name, price, old, href) in enumerate(SERVICES))
    return f'''<section class="sec-line js-spy" id="uslugi">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Услуги</h2></div>
  <ul class="pr-srv wrap">{items}</ul>
  <div class="sec-btn wrap"><a class="btn btn--secondary" href="{R["kosmetologiya"]}">Все услуги косметологии</a></div>
</section>'''


def text_care():
    c1 = (
        '<h3 class="h4 pr-col__title">Рекомендации в первые 7 дней</h3>'
        '<p class="bl">В течение первой недели после контурной пластики или аппаратного лифтинга важно избегать перегрева тканей: исключите сауну, баню, горячие ванны и активные тепловые процедуры. Откажитесь от интенсивного массажа лица и сна лицом в подушку, чтобы ткани и препарат стабилизировались в запланированном положении.</p>'
        '<p class="bl">Наносите солнцезащитные средства с фактором защиты SPF 50 перед выходом на улицу даже в пасмурную погоду. Ультрафиолет разрушает волокна коллагена и эластина, ускоряя фотостарение и углубление кожных заломов в средней трети лица.</p>'
    )
    c2 = (
        '<h3 class="h4 pr-col__title">Как продлить результат</h3>'
        '<p class="bl">Для поддержания плотности дермы врач подбирает домашний уход с антиоксидантами, пептидами и низкомолекулярной гиалуроновой кислотой. Достаточный питьевой режим и стабильный вес помогают сохранить объём мягких тканей и ровный рельеф кожи без резкого провисания.</p>'
        '<p class="bl">Профилактические осмотры у врача-косметолога один-два раза в год позволяют вовремя восполнить гидрорезерв кожи поддерживающими процедурами. Своевременная коррекция требует меньшего объёма препаратов и даёт максимально естественный, долговременный эффект.</p>'
    )
    return spoiler_text(None, "Профилактика и уход за кожей", c1, c2)


def faq():
    items = "".join(f'''<details class="faq__item">
      <summary class="faq__q"><span class="h4">{e(q)}</span><span class="faq__ico" aria-hidden="true"></span></summary>
      <p class="b muted faq__a">{e(a)}</p>
    </details>''' for q, a in FAQ)
    return f'''<section class="sec-line js-spy" id="vopros-otvet">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Вопрос-ответ</h2></div>
  <div class="faq wrap">{items}<a class="btn btn--secondary faq__ask" href="#zapis">Задать вопрос</a></div>
</section>'''


def verified():
    return f'''<section class="sec-line pr-ver">
  <div class="pr-ver__grid wrap">
    <div class="pr-ver__doc">
      <img src="/assets/img/doc1.webp" alt="Еременко Валерий Сергеевич" width="80" height="96" loading="lazy">
      <div>
        <h3 class="h4">Проверено врачом</h3>
        <p class="b muted">Еременко Валерий Сергеевич, пластический хирург, к.м.н.</p>
      </div>
    </div>
    <div class="pr-ver__item">
      <h3 class="h4">Автор статьи</h3>
      <p class="b muted">Медицинская редакция ОН КЛИНИК совместно с отделением косметологии</p>
    </div>
    <div class="pr-ver__dates">
      <div class="pr-ver__item">
        <h3 class="h4">Дата публикации</h3>
        <p class="b muted">12 мая 2025</p>
      </div>
      <div class="pr-ver__item">
        <h3 class="h4">Дата обновления</h3>
        <p class="b muted">02 сентября 2026</p>
      </div>
    </div>
  </div>
</section>'''


def advantages():
    stats_html = B.stats().replace(
        '<section class="sec-line">',
        '<section class="sec-line js-spy" id="pochemu-my">\n  <div class="sec-head wrap"><h2 class="h2 js-reveal">Почему выбирают нас</h2></div>',
        1,
    )
    stats_html = stats_html.replace("опытных пластических хирургов", "профильных отделений клиники")
    return stats_html + "\n" + B.awards()


def reviews():
    import re
    html = B.reviews()
    m = re.search(r'(\s*<div class="sec-btn wrap">.*?</div>)', html, flags=re.S)
    if m:
        btn = m.group(1)
        html = html.replace(btn, "", 1).replace('\n  <ul class="trust wrap">', f'{btn}\n  <ul class="trust wrap">', 1)
    return html


def other_problems():
    cards = "".join(f'''<article class="pr-oth-card js-reveal" style="--i:{i}">
      <a class="pr-oth-card__link" href="{R["problema"]}">
        <div class="pr-oth-card__media"><img src="/assets/img/problemy-i-resheniya/{img}.webp" alt="{e(title)}" width="578" height="326" loading="lazy"></div>
        <div class="pr-oth-card__body">
          <span class="pr-oth-card__tag">{e(tag)}</span>
          <h3 class="h4">{e(title)}</h3>
          <p class="b muted">{e(desc)}</p>
        </div>
      </a>
    </article>''' for i, (img, tag, title, desc) in enumerate(OTHER_PROBLEMS))
    return f'''<section class="sec-line pr-oth">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Другие проблемы</h2></div>
  <div class="pr-oth__grid wrap">{cards}</div>
  <div class="sec-btn wrap"><a class="btn btn--secondary" href="{R["problemy"]}">Показать ещё</a></div>
</section>'''


def build():
    cases_html = B.cases().replace('<section class="sec-line js-carousel">', '<section class="sec-line js-carousel js-spy" id="keisy">', 1)
    docs_html = B.doctors().replace('<section class="sec-line js-carousel">', '<section class="sec-line js-carousel js-spy" id="vrachi">', 1)
    # Порядок секций строго по утверждённому макету 4175:13267 / 4175:13646 (все 5 правок Виталика)
    body = "\n".join([
        B.header(), '<main class="page page--svc page--problema">',
        hero(), island(), intro(),
        stages(), text_causes(), stats(), text_method(),
        services(), cases_html, text_care(),
        faq(), verified(),
        advantages(), reviews(), docs_html,
        B.cta(), other_problems(), B.addresses(),
        "</main>", B.footer(),
    ])
    return f"{SLUG}.html", S.doc(
        "Носогубные складки — причины и коррекция — ОН КЛИНИК", body,
        css=["service.css", "css/problema.css"], body_class="svc",
        desc="Носогубные складки: причины появления, стадии развития, методы коррекции, услуги, кейсы и врачи ОН КЛИНИК.",
        preload=(f"{IMG}/hero-1440.webp 1440w, {IMG}/hero.webp 2400w", "100vw"),
    )


if __name__ == "__main__":
    name, html = build()
    (Path(__file__).resolve().parent.parent.parent / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
