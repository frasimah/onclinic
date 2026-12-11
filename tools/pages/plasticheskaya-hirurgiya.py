#!/usr/bin/env python3
"""Раздел «Пластическая хирургия». Тексты — дословно из макетов «Раздел / Пластическая хирургия — 1920» / «— 390».
Собрать: python3 tools/pages/plasticheskaya-hirurgiya.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _sections as X  # noqa: E402
from _sections import B, NB, R, e, head, rule  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import layout as S  # noqa: E402

SLUG = "plasticheskaya-hirurgiya"
IMG = f"/assets/img/{SLUG}"

TOC = [("napravleniya", "Направления"), ("operacii", "Популярные операции"), ("akcii", "Акции"),
       ("pochemu", "Почему выбирают нас"), ("vrachi", "Врачи"), ("keisy", "Кейсы"), ("faq", "Вопрос-ответ")]

PROMOS = [("promo1", "Все пластические операции*", "<b>со скидкой 50%</b>"),
          ("promo2", "Азиатская блефаропластика", f"<b>от 64{NB}640 ₽</b> вместо 129{NB}280 ₽"),
          ("promo1", "Консультация хирурга", "<b>бесплатно</b> + план операции")]

LEAD = "Пластическую хирургию называют «медициной молодости и красоты»"
PARAS = ["Современные технологии эстетической и анти-age терапии позволяют добиться максимального косметического эффекта при минимальном воздействии на организм. В медицинском центре ОН КЛИНИК в Москве вам сделают любую операцию на лице и теле лучшие специалисты в области пластической хирургии.",
         "Специалисты клиники антивозрастной медицины помогут вашей коже оставаться гладкой, чистой и ухоженной в любом возрасте. Часто стойкие дефекты появляются из-за заболеваний внутренних органов. В нашем центре косметологии и пластической хирургии проводятся комплексные обследования пациентов, что позволяет нам находить причины проблем и устранять их.",
         "У нас представлены все известные в Европе методики эстетической медицины: консультация по снижению веса, нормализация гормонального баланса, удаление нежелательных волос, избавление от морщин и многое другое."]

DIRS = [("dir1", "Пластика лица", "Круговая подтяжка, блефаропластика, ринопластика, отопластика, ментопластика и липофилинг — коррекция черт и возрастных изменений лица."),
        ("dir2", "Пластика тела", "Маммопластика, абдоминопластика, липосакция, брахиопластика и липомоделирование — работа с формой и пропорциями фигуры."),
        ("dir3", "Женская интимная пластика", "Интимная пластика для женщин: коррекция формы, объёма и эстетики, в том числе после родов."),
        ("dir4", "Пластика для мужчин", "Гинекомастия, коррекция живота и боков, подтяжка лица и век — операции с учётом мужской анатомии.")]

OPS = [("op1", "Маммопластика", "Увеличение и коррекция формы грудных желёз", f"260{NB}000 ₽", "#"),
       ("op2", "Блефаропластика", "Устраняем морщины, мешки и асимметрию век", f"от 63{NB}250 ₽", R["blefaroplastika"]),
       ("op3", "Ринопластика", "Коррекция формы носа и его кончика", f"от 199{NB}000 ₽", R["rinoplastika"]),
       ("op4", "Липосакция", "Удаление локальных жировых отложений", f"от 39{NB}680 ₽", "#"),
       ("op5", "Абдоминопластика", "Плоский живот и подтянутая кожа", f"от 258{NB}550 ₽", "#")]

AKCII = [("ak1", "Грудь «под ключ»", f"260{NB}000 ₽", f"380{NB}000 ₽"),
         ("ak2", "Ринопластика «под ключ»", f"199{NB}000 ₽", f"395{NB}430 ₽"),
         ("ak3", "Блефаропластика −20%", f"63{NB}250 ₽", f"126{NB}500 ₽")]

# награды: (картинка или None — пустая плашка «логотип от заказчика», вписать целиком?, подпись)
AWARDS = [("aw1", True, "«Хрустальный лотос», 2025 — лучшая клиника пластической хирургии и косметологии"),
          ("aw2", True, "«Грация», 2025"), (None, False, "Diamond Beauty, 2025"), ("aw4", False, "My Surgeon, 2025"),
          ("aw5", False, "«Многопрофильная клиника года»"), ("aw6", True, "Почётные знаки Минздрава РФ"),
          ("aw7", False, "«Наследие страны», 2019"), ("aw8", False, "«Выбор пациентов»"), ("aw9", False, "«Компания года»")]

STEPS = [("1 ЭТАП", "Консультация", "Осмотр, обсуждение задачи и компьютерное моделирование результата. Бесплатно"),
         ("2 ЭТАП", "Обследование", "Анализы крови, коагулограмма, ЭКГ и флюорография, при необходимости — терапевт"),
         ("3 ЭТАП", "Операция", "Под общим наркозом в собственной операционной клиники, длительность 1,5–3 часа"),
         ("4 ЭТАП", "Реабилитация", "Стационар 1–2 дня, затем аппаратное восстановление: микротоки и ТЕКАР-терапия"),
         ("5 ЭТАП", "Осмотр", "Контрольные визиты по графику: снятие фиксирующей повязки на 7–10-й день"),
         ("6 ЭТАП", "Результат", "Окончательная форма стабилизируется в течение 12–18 месяцев")]

CASES_LEAD = "Каждая работа — это план операции, подбор методики и сопровождение до полного восстановления. Мы публикуем результаты только с письменного согласия пациента, без ретуши и без смены ракурса между кадрами. Как хирург принимает решение о методике и что влияет на итог."
CASES = [(f"{IMG}/case1", "Пластика лица · Ринопластика", None, "Ким Денис Сонхаевич"),
         (f"{IMG}/case2", "Пластика лица · Ринопластика", None, "Ким Денис Сонхаевич"),
         ("/assets/img/case1", "Пластика лица · Фейслифтинг", None, "Еременко Валерий Сергеевич")]

FAQ = ["Отек после операции сохраняется неделю. Это нормально?", "Будут ли видны шрамы после блефаропластики?",
       "Как подготовиться к операции и какие анализы нужны?", "Через сколько дней можно вернуться к работе?",
       "Какой наркоз используется и насколько это безопасно?", "Что входит в стоимость операции и можно ли оформить рассрочку?"]


def dirs():
    cards = "".join(f'''<article class="dir sx-dir js-reveal" style="--i:{i % 2}">
      <div class="dir__photo"><img src="{IMG}/{img}.webp" alt="" loading="lazy" width="300" height="400"></div>
      <div class="dir__body">
        <div class="dir__text"><h3 class="h3">{e(t)}</h3><p class="b muted">{e(d)}</p></div>
        <a class="btn btn--secondary dir__btn" href="{R["uslugi"]}">Смотреть услуги</a>
      </div>
    </article>''' for i, (img, t, d) in enumerate(DIRS))
    return f'''<section class="sec-line sx-sec js-spy" id="napravleniya">{head("Направления", "Направления пластической хирургии ОН КЛИНИК.")}
  <div class="dirs sx-dirs wrap">{cards}</div>
</section>'''


def operations():
    cards = "".join(f'''<article class="sx-op">
      <div class="sx-op__photo"><img src="{IMG}/{img}.webp" alt="" loading="lazy" width="336" height="480"></div>
      <div class="sx-op__body">
        <div class="sx-op__text"><h3 class="h4">{e(t)}</h3><p class="b muted">{e(d)}</p></div>
        <div class="sx-op__price"><p class="lbl-m muted">Бесплатная консультация хирурга</p><p class="lbl">{p}</p></div>
        <a class="btn btn--secondary sx-more" href="{link}">Подробнее</a>
      </div>
    </article>''' for img, t, d, p, link in OPS)
    return f'''<section class="sec-line sx-sec js-spy js-carousel" id="operacii">{head("Популярные операции", nav="1/1")}
  <div class="track sx-ops js-track">{cards}</div>
</section>'''


def akcii():
    cards = "".join(f'''<article class="sx-ak js-reveal" style="--i:{i}">
      <div class="sx-ak__photo"><img src="{IMG}/{img}.webp" alt="" loading="lazy" width="580" height="870"></div>
      <div class="sx-ak__body">
        <span class="sx-badge">до 31 августа</span>
        <h3 class="h3 sx-ak__title">{e(t)}</h3>
        <p class="sx-ak__price"><span class="h4">{p}</span><s class="lbl muted">{old}</s></p>
        <a class="btn btn--secondary sx-more" href="{R["novost"]}">Подробнее об акции</a>
      </div>
    </article>''' for i, (img, t, p, old) in enumerate(AKCII))
    return f'''<section class="sec-line sx-sec js-spy" id="akcii">{head("Акции", "Действующие предложения клиники. Сроки и цены — с сайта ОН КЛИНИК.")}
  <div class="sx-aks track">{cards}</div>
</section>'''


def awards_grid():
    items = []
    for img, fit, cap in AWARDS:
        pic = f'<img class="{"is-fit" if fit else ""}" src="{IMG}/{img}.webp" alt="" loading="lazy" width="275" height="154">' if img else ""
        items.append(f'<figure class="sx-awg__item"><div class="sx-awg__img{"" if img else " is-empty"}">{pic}</div><figcaption class="b muted">{e(cap)}</figcaption></figure>')
    return f'''<section class="sec-line sx-sec sx-awg-sec">{head("Награды")}
  <div class="sx-awg track">{"".join(items)}</div>
  <div class="sec-btn wrap"><a class="btn btn--secondary sx-more" href="#">Все награды клиники</a></div>
</section>'''


def stages():
    return f'''<section class="sec-line sx-sec sx-steps">{head("Этапы работы")}
  {X.steps(STEPS)}
  <div class="sec-btn wrap"><a class="btn btn--secondary" href="#">Подробнее о подготовке</a></div>
</section>'''


def build():
    content = "\n".join([
        X.hero(SLUG, "plastika", "пластическая хирургия", "Пластическая хирургия",
               "Естественные результаты, современные методики и внимательное отношение на каждом этапе — от первой консультации до полного восстановления",
               "Естественные результаты, современные методики и внимательное отношение",
               "Записаться на бесплатную консультацию", "Записаться на бесплатную консультацию", PROMOS),
        X.island(TOC),
        X.intro(TOC, LEAD, PARAS, "plastika"),
        rule(), dirs(),
        rule(), operations(),
        rule(), akcii(),
        rule(), X.why("pochemu"), X.awards_row(),
        rule(), awards_grid(),
        X.doctors("Врачи", "vrachi"),
        rule(), stages(),
        X.cases(CASES, lead=CASES_LEAD),
        rule(), X.reviews(),
        X.faq(FAQ),
        B.cta(),
        B.addresses(),
    ])
    html = S.page("Пластическая хирургия — ОН КЛИНИК", content, css=X.CSS, inner=False, main_class="page--sx page--plastika",
                  desc="Тестовая страница раздела ОН КЛИНИК: пластическая хирургия.",
                  preload=(f"{IMG}/hero-1440.webp 1440w, {IMG}/hero.webp 2400w", "100vw"))
    return f"{SLUG}.html", html


if __name__ == "__main__":
    X.write(*build())
