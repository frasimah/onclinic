#!/usr/bin/env python3
"""Собирает index.html тестовой Главной ОН КЛИНИК. Тексты — дословно из макета «Главная - 1920» / «Главная — 390»."""
from html import escape
from pathlib import Path

from routes import R, by_label

ROOT = Path(__file__).resolve().parent.parent
NB = " "

ARR = '<svg class="arr" viewBox="0 0 8 8" aria-hidden="true"><path d="M1 7 7 1M2.5 1H7v4.5" fill="none" stroke="currentColor"/></svg>'
CHEV = '<svg class="chev" viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>'
KNOB = '<svg width="22" height="14" viewBox="0 0 22 14" aria-hidden="true"><path d="M7 1 1 7l6 6M15 1l6 6-6 6" fill="none" stroke="#101010" stroke-width="1.4"/></svg>'


def e(s):
    return escape(s, quote=True)


FAQ_ANSWERS = [
    ("отек после операции", "Да, умеренный отёк в первые 7–14 дней — естественный этап восстановления тканей. Для ускорения реабилитации в клинике назначают микротоковую терапию и аппаратный лимфодренаж."),
    ("видны шрамы после блефаропластики", "Разрез проходит в естественной складке верхнего века или по ресничному краю нижнего века. После полного заживления (обычно 2–3 месяца) след практически незаметен."),
    ("подготовиться к операции", "Перед операцией проводится бесплатная консультация хирурга и стандартное предоперационное обследование: общий и биохимический анализ крови, коагулограмма, ЭКГ и консультация анестезиолога. Все анализы можно сдать в клинике за один день."),
    ("вернуться к работе", "К офисной работе и привычному ритму большинство пациентов возвращаются через 7–10 дней после снятия фиксирующей повязки. Интенсивные физические нагрузки ограничивают на 3–4 недели."),
    ("какой наркоз используется", "В собственной операционной ОН КЛИНИК применяется современный безопасный эндотрахеальный или внутривенный наркоз под непрерывным контролем опытного анестезиолога-реаниматолога."),
    ("входит в стоимость операции", "В стоимость входят операция, наркоз, пребывание в комфортабельном стационаре и послеоперационные осмотры. В клинике доступна беспроцентная рассрочка — подробности уточняйте на консультации."),
    ("больно", "Процедура проводится с аппликационной анестезией, поэтому ощущения сводятся к лёгкому покалыванию и вполне комфортны."),
    ("когда виден результат", "Первое увлажнение и свежесть заметны уже через 3–5 дней после сеанса, а выраженный эффект уплотнения кожи формируется к концу курса из 3–4 процедур."),
    ("сколько держится эффект", "В среднем результат сохраняется от 6 до 10 месяцев и зависит от возраста, исходного состояния кожи и домашнего ухода."),
    ("летом", "Да, биоревитализацию можно проводить летом — инъекции восстанавливают уровень влаги после солнца, важно лишь использовать защиту SPF 50 в первые две недели."),
]
DEFAULT_FAQ_ANSWER = "Точный ответ с учётом ваших индивидуальных особенностей врач даст на бесплатной очной консультации в ОН КЛИНИК."


def faq_answer(question):
    low = question.lower()
    for key, ans in FAQ_ANSWERS:
        if key in low:
            return ans
    return DEFAULT_FAQ_ANSWER


def snav(label, count="1/1"):
    return f'''<div class="snav js-snav">
      <button class="snav__btn js-prev" type="button" aria-label="{e(label)}: назад">←</button>
      <span class="snav__count js-count-label">{count}</span>
      <button class="snav__btn js-next" type="button" aria-label="{e(label)}: вперёд">→</button>
    </div>'''


# ---------- данные ----------
NAV = [("Услуги", True), ("Врачи", False), ("Акции", False), ("О нас", True), ("Пациентам", True), ("Адреса клиник", False), ("Наши сайты", True)]
NAV_HREF = {"Услуги": R["uslugi"], "Врачи": R["vrachi"], "Акции": R["akcii"], "Пациентам": R["pacientam"], "Адреса клиник": R["kliniki"]}

STATS = [
    ("17", 17, "", "опытных пластических хирургов", "Заслуженные врачи России, регулярно повышающие свою квалификацию, доктора и кандидаты медицинских наук, победители международных конкурсов"),
    ("50+", 50, "+", "видов пластических операций", "Пластическая хирургия лица и тела для мужчин и женщин, редкие, комплексные, повторные операции. Сужение талии без удаления ребер, липоскульптура, пьезоринопластика"),
    ("30", 30, "", "лет опыта", "Заслуженные врачи России, регулярно повышающие свою квалификацию, доктора и кандидаты медицинских наук, победители международных конкурсов"),
]

AWARDS = [
    ("award-kp", "ОН КЛИНИК признана в рейтинге КП лучшей клиникой по подтяжке лица в 2025 году"),
    ("award-lotos", "Премия «Хрустальный лотос - 2025» в номинации «Лучшая клиника пластической хирургии и косметологии»"),
    ("award-gracia", "ОН КЛИНИК номинирован на премию «Грация», как лучшая клиника пластической хирургии и косметологии"),
]

DIRS = [
    ("dir1", "Трихология", "Трихологи: проблемы волос и кожи головы. Авторская пересадка при любом облысении",
     ["Лечение выпадения волос", "Лечение перхоти", "Лечение волос", "Дарсонвализация", "Диагностика", "Мезотерапия", "Озонотерапия", "Плазмотерапия"]),
    ("dir2", "Медицинский маникюр и педикюр", "Медицинский маникюр и педикюр: стерильно, косметика, Германия. Без операции: мозоли, вросшие ногти, грибок",
     ["Маникюр", "Педикюр", "Удаление мозолей", "Уход за проблемной стопой"]),
    ("dir3", "Пластическая хирургия", "Anti-age технологии в Москве: эстетичный результат, минимальное вмешательство",
     ["Пластика для мужчин", "Пластика лица", "Пластика тела", "Женская интимная пластика"]),
    ("dir4", "Косметология", "Клиника антивозрастной медицины: гладкая кожа, удаление причин проблем. Всё как в Европе",
     ["Инъекционная косметология", "Аппаратная косметология", "Коррекция фигуры", "Косметология для мужчин", "Лазерная косметология", "Пилинги и уходы за кожей", "Терапевтическая косметология", "Удаление образований и дефектов кожи"]),
]

DOCS = [
    ("Еременко Валерий Сергеевич", "Стаж: 25 лет", "Пластический хирург широкого профиля, кандидат медицинских наук, заведующий отделением пластической хирургии", "67 отзывов", "Арбатская", "blue",
     ["Блефаропластика (пластика век)", "Маммопластика", "Липосакция", "Абдоминопластика", "Пластика для мужчин", "Гинекомастия у мужчин"], None,
     "Лучший пластический хирург по хирургической коррекции формы груди и увеличению ее объема (2016)", "Маммопластика", "ещё 5"),
    ("Семенова Юлия Игоревна", "Стаж: 7 лет", "Пластический хирург", "59 отзывов", "Арбатская", "blue",
     ["Блефаропластика (пластика век)", "Отопластика", "Липосакция", "Абдоминопластика", "Подтяжка груди"], None,
     "Участие в ежегодных конференциях на постоянной основе", "Отопластика", "ещё 4"),
    ("Зиятдинов Халиль Камилевич", "Стаж: 15 лет", "Пластический хирург", "22 отзыва", "Арбатская", "blue",
     ["Блефаропластика (пластика век)", "Маммопластика", "Абноминопластика", "Круговая подтяжка SMAS", "Эндоскопическая подтяжка лица"], "+1",
     "Премия ПроДокторов 2022 2 место среди пластических хирургов Татарстана", "Маммопластика", "ещё 4"),
    ("Майский Иван Алексеевич", "Стаж: 22 года", "Пластический хирург", "23 отзыва", "Арбатская", "blue",
     ["Блефаропластика (пластика век)", "Ринопластика", "Маммопластика", "Круговая подтяжка SMAS", "Эндоскопическая подтяжка лица"], "+1",
     "Грамота за многолетний добросовестный труд Минздрава РФ", "Ринопластика", "ещё 4"),
    ("Ганьшин Вячеслав Павлович", "Стаж: 19 лет", "Пластический хирург", "10 отзывов", "Таганская", "tag",
     ["Блефаропластика (пластика век)", "Маммопластика", "Липосакция", "Круговая подтяжка SMAS", "Абдоминопластика"], None,
     "Член Российского общества пластических, реконструктивных и эстетических хирургов (РОПРЭХ)", "Маммопластика", "ещё 4"),
    ("Глебова Юлия Борисовна", "Стаж: 26 лет", "Пластический хирург, врач высшей категории, кандидат медицинских наук", "19 отзывов", "Таганская", "tag",
     ["Блефаропластика (пластика век)", "Маммопластика", "Абдоминопластика", "Круговая подтяжка SMAS", "Эндоскопическая подтяжка лица", "Чек-лифтинг"], None,
     "Проводит все виды блефаропластики и маммопластики", "Маммопластика", "ещё 5"),
]

CASE_TEXT = "Пациентка 52 лет с провисанием кожи и выраженными носогубными складками. Проведен фейслифтинг средней и нижней зоны с липофилингом. Результат — естественный контур лица и заметное омоложение."
CASES = [("case1", "Фейслифтинг", CASE_TEXT, "Майский Иван Алексеевич"), ("case2", "Фейслифтинг", CASE_TEXT, "Майский Иван Алексеевич")]

# полные тексты — из макета «Врач — 1920» (узлы 3029:15917, 3029:15930); обрезку делает line-clamp
REVIEWS = [
    ("А", "Александра", "25 сентября 2023", "Риносептопластика",
     "Обращалась с целью проведения риносептопластики. Была сильная асимметрия, искривлена носовая перегородка, достаточно массивная хрящевая часть. Я довольна результатом проведённой операции. Носик получился аккуратный, эстетичный, ровный и что, пожалуй, для меня было главное, очень естественный! Операция была месяц назад, никаких осложнений не возникло, не было ни синяков, ни сильных отеков. Очень довольна работой доктора Майского! Золотые руки ☺️ Рекомендую обращаться.",
     "Майский Иван Алексеевич"),
    ("Л", "Лариса", "05 сентября 2024", "Консультация хирурга",
     "Пришла на консультацию. Только про одному вопросу. Во первых доктор мне очень понравился. Говорит только по делу, на все мои вопросы отвечал быстро и доступно для моего понимания, уже через 5 минут знала, что он мой врач. И естественно после моих вопросов и моего решения, в итоге была не одна процедура, а несколько запланировали. Нисколько не нервничала, интуиция говорила что все ок. Я очень очень рада что звёзды так встали и я попала к своему врачу. Спасибо вам огромное и Удачи во всем!",
     "Зиятдинов Халиль Камилевич"),
    ("Е", "Елена", "18 мая 2025", "Блефаропластика верхних век",
     "Делала верхнюю блефаропластику у Валерия Сергеевича Еременко. Очень переживала за швы и долгую реабилитацию, но все прошло максимально комфортно. Уже через десять дней вернулась к работе, взгляд стал открытым и свежим, при этом лицо осталось абсолютно естественным. Спасибо команде клиники за внимание и заботу на каждом этапе.",
     "Еременко Валерий Сергеевич"),
    ("М", "Марина", "14 марта 2025", "Маммопластика",
     "Долго выбирала клинику и хирурга, остановилась на ОН КЛИНИК и ни разу не пожалела. Подробная консультация, 3D-моделирование, четкий план обследования и внимательный стационар. Результат превзошел ожидания — форма максимально гармоничная, реабилитация прошла спокойно.",
     "Ганьшин Вячеслав Павлович"),
]
TRUST = [("trust1", "97% пациентов рекомендуют клинику"), ("trust2", "Награда «Хорошее место 2025»"), ("trust3", "4.8 - рейтинг клиники на 2ГИС"), ("trust4", "83% пациентов рекомендуют клинику")]

CLINICS = {
    "tag": dict(tab=f"м.{NB}Таганская", title="ОН Клиник на Таганской", metro=f"м.{NB}Таганская, Марксистская",
                addr=f"Москва, ул.{NB}Воронцовская, д.{NB}8, стр.{NB}4-6; д.{NB}13/14, стр.{NB}9", hours="8:00 — 21:00, ежедневно",
                label="Таганская", d=(71.78, 89.15), m=(78.86, 71.18), big=True),
    "park": dict(tab=f"м.{NB}Парк Культуры", title="ОН Клиник на Парке культуры", metro=f"м.{NB}Парк культуры",
                 addr=f"Москва, Зубовский бульвар, д.{NB}35, стр.{NB}1", hours="8:00 — 21:00, ежедневно",
                 label="Парк культуры", d=(27.39, 92.07), m=(21.71, 72.94)),
    "cvet": dict(tab=f"м.{NB}Цветной Бульвар/Трубная", title="ОН Клиник на Цветном бульваре", metro=f"м.{NB}Цветной бульвар, Трубная",
                 addr=f"Москва, Цветной бульвар, д.{NB}30, корп.{NB}2", hours="8:00 — 21:00, ежедневно",
                 label="Цветной бульвар", d=(50.11, 5.37), m=(50.86, 20.59)),
    "arb": dict(tab=f"м.{NB}Арбатская/Смоленская", title="ОН Клиник на Новом Арбате", metro=f"м.{NB}Арбатская, Смоленская, Боровицкая",
                addr=f"Москва, ул.{NB}Большая Молчановка, 32, стр.{NB}1", hours="Клиника 9:00 — 21:00, колл-центр 8:00 — 23:00",
                label="Новый Арбат", d=(28.22, 52.07), m=(22.86, 48.53)),
}
TAB_ORDER = ["tag", "park", "cvet", "arb"]

FOOTER = [
    ("Услуги", ["Пластическая хирургия", "Косметология", "Трихология", "Медицинский маникюр и педикюр", "Программы", "Акции"]),
    ("О центре", ["О нас", "Администрация", "Наши врачи", "Клиники", "Новости", "Видео", "Отзывы", "Вакансии"]),
    ("Пациентам", ["Способы оплаты", "Лечение в кредит", "Программа лояльности", "Средства по уходу", "Проблемы и решения", "Beauty блог", "Справки и документы", "Вызов врача на дом", "Вопрос — ответ"]),
    ("Всё о здоровье", ["Справочник заболеваний", "Проблемы и решения", "Beauty блог", "Полезная информация", "Кейсы"]),
    ("Правовая информация", ["Лицензии и сертификаты", "Контактная информация", "Пользовательское соглашение", "Соглашение о персональных данных", "Карта сайта"]),
]

# «Меню / второй уровень — состояние «Услуги» раскрыто» (десктоп) и «Меню — 390 · «Услуги» раскрыты» (телефон):
# раздел, ключ страницы раздела, ссылка «все услуги» на телефоне, пункты
MEGA = [
    [("Пластическая хирургия", "plastika", "Все услуги пластической хирургии",
      ["Приём пластического хирурга", "Пластика лица", "Блефаропластика", "Ринопластика", "Пластика тела", "Пластика для мужчин", "Интимная пластика для женщин", "Центр реабилитации"])],
    [("Косметология", "kosmetologiya", None,
      ["Приём врача-косметолога", "Аппаратная косметология", "Инъекционная косметология", "Терапевтическая косметология",
       "Удаление образований и дефектов кожи", "Лазерная косметология", "Коррекция фигуры", "Косметология для мужчин",
       "Нитевой лифтинг", "Подтяжка декольте", "Пилинги и уходы за кожей"])],
    [("Трихология", None, None,
      ["Плазмотерапия (плазмолифтинг)", "Фотодинамическая терапия HELEO4", "Озонотерапия волосистой части головы",
       "Диагностика в трихологии", "Себорея кожи головы", "Лечение выпадения волос", "Лечение волос", "Мезотерапия Meso-Genesis"])],
    [("Подология", None, None, ["Маникюр", "Педикюр", "Удаление мозолей", "Уход за проблемной стопой"]),
     ("Коррекция фигуры", None, None, ["Консультация диетолога", "Аппаратный лимфодренажный массаж", "LPG массаж", "Ручной массаж",
                                      "Обертывание от целлюлита", "Озонотерапия при целлюлите"])],
]
# «Dropdown / Наши сайты»
SITES = [("ОН КЛИНИК", "onclinic.ru"), ("Пластическая хирургия и косметология", "plastica.onclinic.ru"),
         ("Стоматология", "stomatology.onclinic.ru"), ("ОН КЛИНИК Бейби — детская клиника", "baby.onclinic.ru"),
         ("Юнион Клиник, Санкт-Петербург", "unionclinic.ru"), ("ОН КЛИНИК Рязань", "onclinic-ryazan.ru")]

# города клиник и подписи к ним — из макетов «Наши клиники» и «Меню / второй уровень»; окно выбора — в layout.py
CITIES = [("Москва", f"4{NB}клиники: Таганская, Новый Арбат, Цветной бульвар, Парк культуры"),
          ("Санкт-Петербург", f"Юнион Клиник · м.{NB}Звенигородская, ул.{NB}Марата, д.{NB}69, корп.{NB}В"),
          ("Рязань", f"ОН Клиник · ул.{NB}Чапаева, д.{NB}57")]


# ---------- блоки ----------
def _drop_links(name):
    """Пункты выпадающих «О нас» и «Пациентам» — те же, что в колонках подвала; «Наши сайты» — по макету."""
    if name == "Наши сайты":
        return [(f'<b>{e(t)}</b><span>{e(u)}</span>', f"https://{u}", True) for t, u in SITES]
    col = {"О нас": "О центре", "Пациентам": "Пациентам"}[name]
    return [(f"<b>{e(x)}</b>", by_label(x), False) for x in dict(FOOTER)[col]]


def mega():
    cols = []
    for col in MEGA:
        groups = []
        for title, key, all_label, items in col:
            head_href = R[key] if key else R["uslugi"]
            lis = "".join(f'<li><a class="js-close" href="{by_label(x)}">{e(x)}{CHEV}</a></li>' for x in items)
            if all_label and key:
                lis += f'<li class="mega__m-all"><a class="js-close" href="{R[key]}">{e(all_label)}</a></li>'
            groups.append(
                f'''<div class="mega__group"><div class="mega__head-row"><a class="mega__head js-close" href="{head_href}">{e(title)} →</a><button class="mega__head-tog js-sub" type="button" aria-expanded="false" aria-label="Подразделы: {e(title)}">{CHEV}</button></div>
          <div class="mega__list-wrap"><ul class="mega__list">{lis}</ul></div></div>'''
            )
        cols.append(f'<div class="mega__col">{"".join(groups)}</div>')
    return f'''<div class="mega js-mega" id="mega">
    <div class="mega__in">
      <div class="mega__cols">{"".join(cols)}</div>
      <a class="mega__all js-close" href="{R["uslugi"]}">Смотреть все услуги</a>
    </div>
  </div>'''


def search_drop():
    """Выпадающий список поиска (единая разметка для десктопа и мобильных)."""
    tags = ["Блефаропластика", "Маммопластика", "Ринопластика", "Омоложение Heleo 4", "Биоревитализация", "Приём хирурга"]
    services = [
        ("Блефаропластика верхних век", "Пластическая хирургия · от 63 250 ₽", R["blefaroplastika"], "блефаропластика веки хирургия"),
        ("Блефаропластика нижних век", "Пластическая хирургия · от 75 000 ₽", R["blefaroplastika"], "блефаропластика веки хирургия"),
        ("Круговая блефаропластика", "Пластическая хирургия · от 126 500 ₽", R["blefaroplastika"], "блефаропластика веки хирургия"),
        ("Трансконъюнктивальная блефаропластика", "Пластическая хирургия · от 82 000 ₽", R["blefaroplastika"], "блефаропластика веки хирургия"),
        ("Ринопластика", "Пластическая хирургия · скидка 50%", R["rinoplastika"], "ринопластика нос пластика"),
        ("Биоревитализация", "Инъекционная косметология", R["biorevitalizaciya"], "биоревитализация косметология кожа инъекции"),
        ("Маммопластика", "Пластическая хирургия · от 83 650 ₽", R["plastika"], "маммопластика грудь под ключ пластика"),
    ]
    promos = [
        ("Блефаропластика — омоложение глаз от 63 250 ₽", "до 30 сентября 2026", R["novost"], "блефаропластика глаза веки акция скидка"),
        ("Безопасная блефаропластика «под ключ»", "до 30 сентября 2026", R["blefaroplastika"], "блефаропластика акция под ключ"),
        ("Грудь «под ключ» за 260 000 ₽", "с 8 по 30 июня 2026", R["lending"], "маммопластика грудь под ключ акция"),
        ("Маммопластика со скидкой 50%", "до 30 сентября 2026", R["novost"], "маммопластика грудь акция скидка"),
        ("Омоложение Heleo 4 — от 7 480 ₽", "до 30 сентября 2026", R["novost"], "heleo 4 омоложение косметология акция"),
    ]
    loupe = '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="9" cy="9" r="6.25" stroke="currentColor" stroke-width="1.5"/><path d="M13.8 13.8 17.5 17.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>'
    cross = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3.5 3.5 12.5 12.5M12.5 3.5 3.5 12.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg>'
    chev = '<svg class="sdrop__chev" width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M5.25 3 9.25 7l-4 4" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

    tags_html = "".join(f'<button class="sdrop__tag js-search-tag" type="button" data-search-tag="{e(t)}">{e(t)}</button>' for t in tags)
    svc_html = "".join(
        f'<a class="sdrop__item js-search-item" href="{href}" data-search-terms="{e((title + " " + meta + " " + terms).lower())}">'
        f'<span class="sdrop__itxt"><span class="sdrop__ititle js-search-hl">{e(title)}</span><span class="sdrop__isub">{e(meta)}</span></span>{chev}</a>'
        for title, meta, href, terms in services
    )
    doc_items = []
    for name, exp, role, _, _, _, chips, *_ in DOCS:
        parts = name.split()
        initials = (parts[0][0] + (parts[1][0] if len(parts) > 1 else "")).upper()
        sub = f"{role.split(',')[0]} · {exp}"
        terms = f"{name} {role} {' '.join(chips)}".lower()
        doc_items.append(
            f'<a class="sdrop__item sdrop__item--doc js-search-item" href="{R["vrach"]}" data-search-terms="{e(terms)}">'
            f'<span class="sdrop__avatar" aria-hidden="true">{e(initials)}</span>'
            f'<span class="sdrop__itxt"><span class="sdrop__ititle sdrop__ititle--med js-search-hl">{e(name)}</span><span class="sdrop__isub">{e(sub)}</span></span>{chev}</a>'
        )
    promo_html = "".join(
        f'<a class="sdrop__promo js-search-item" href="{href}" data-search-terms="{e((title + " " + date + " " + terms).lower())}">'
        f'<span class="sdrop__badge">Акция</span><span class="sdrop__ptitle js-search-hl">{e(title)}</span><span class="sdrop__pdate">{e(date)}</span></a>'
        for title, date, href, terms in promos
    )
    return f'''<div class="sdrop js-search-panel" id="search-panel" aria-hidden="true">
  <div class="sdrop__top">
    <div class="sdrop__field">
      <span class="sdrop__ico" aria-hidden="true">{loupe}</span>
      <input class="sdrop__input js-search-input" type="search" placeholder="Поиск по услугам, врачам и акциям…" autocomplete="off" aria-label="Поиск по сайту">
      <button class="sdrop__clear js-search-clear" type="button" aria-label="Очистить" hidden>{cross}</button>
      <button class="btn btn--primary sdrop__submit js-search-submit" type="button" data-default-href="{R["uslugi"]}">Найти</button>
    </div>
    <button class="sdrop__close js-search-close" type="button" aria-label="Закрыть поиск">{cross}</button>
  </div>
  <div class="sdrop__tags js-track">
    <span class="sdrop__tags-label">Часто ищут:</span>
    {tags_html}
  </div>
  <hr class="sdrop__rule">
  <div class="sdrop__grid js-search-grid">
    <div class="sdrop__col js-search-col" data-search-col="services" data-default-limit="4" data-mobile-limit="3">
      <div class="sdrop__col-head"><span>Услуги</span><span class="js-search-count">4</span></div>
      <div class="sdrop__list">{svc_html}</div>
    </div>
    <div class="sdrop__col js-search-col" data-search-col="doctors" data-default-limit="3" data-mobile-limit="2">
      <div class="sdrop__col-head"><span>Врачи</span><span class="js-search-count">3</span></div>
      <div class="sdrop__list">{"".join(doc_items)}</div>
    </div>
    <div class="sdrop__col js-search-col" data-search-col="promos" data-default-limit="2" data-mobile-limit="1">
      <div class="sdrop__col-head"><span>Акции</span><span class="js-search-count">2</span></div>
      <div class="sdrop__list sdrop__list--promos">{promo_html}</div>
    </div>
  </div>
  <p class="sdrop__empty js-search-empty" hidden>По вашему запросу ничего не найдено</p>
  <a class="sdrop__all js-search-all" href="{R["uslugi"]}">Показать все результаты (<span class="js-search-total">9</span>)</a>
</div>'''


def header():
    nav = []
    for name, drop in NAV:
        link = NAV_HREF.get(name)
        if not drop:
            nav.append(f'<a class="js-close" href="{link or "#"}">{e(name)}</a>')
            continue
        label = (f'<a class="hdr__dd-label js-close" href="{link}">{e(name)} {CHEV}</a>' if link
                 else f'<button class="hdr__dd-label js-sub" type="button" aria-expanded="false">{e(name)} {CHEV}</button>')
        sub_btn = f'<button class="hdr__sub-tog js-sub" type="button" aria-expanded="false" aria-label="Меню раздела: {e(name)}">{CHEV}</button>'
        if name == "Услуги":
            nav.append(f'<div class="hdr__dd hdr__dd--mega js-dd js-dd-mega"><div class="hdr__dd-row">{label}{sub_btn}</div>{mega()}</div>')
        else:
            items = "".join(f'<a class="dd__item js-close" href="{h}"{" target=\"_blank\" rel=\"noopener\"" if ext else ""}>{lab}</a>' for lab, h, ext in _drop_links(name))
            nav.append(f'<div class="hdr__dd js-dd"><div class="hdr__dd-row">{label}{sub_btn}</div><div class="dd__panel"><div>{items}</div></div></div>')
    nav.append('<button class="hdr__search-btn js-search-toggle" type="button" aria-label="Поиск" aria-expanded="false" aria-controls="search-panel"><svg class="hdr__search" viewBox="0 0 18 18" aria-hidden="true"><circle cx="7.5" cy="7.5" r="6.5" fill="none" stroke="#fff"/><path d="m12.5 12.5 5 5" stroke="#fff"/></svg></button>')
    nav_foot = '''<div class="hdr__nav-foot">
      <a class="hdr__nav-phone" href="tel:+74952232222">8 495 223-22-22</a>
      <span class="muted">Ежедневно: с 8:00 до 23:00</span>
      <a class="btn btn--primary js-close" href="#zapis">Записаться</a>
    </div>'''
    return f'''<header class="hdr js-hdr">
  <div class="hdr__city"><button class="hdr__city-btn js-city" type="button" aria-haspopup="dialog" aria-controls="cmodal"><span>Пластическая хирургия г.{NB}<span class="js-city-name">{CITIES[0][0]}</span></span>{CHEV}</button></div>
  <div class="hdr__bar">
    <a class="hdr__logo" href="/" aria-label="ОН КЛИНИК — на главную"><img src="/assets/icons/logo.svg" alt="ОН КЛИНИК" width="187" height="26"></a>
    <nav class="hdr__nav js-nav" aria-label="Главное меню">{"".join(nav)}{nav_foot}</nav>
    <div class="hdr__contacts"><a class="hdr__phone" href="tel:+74952232222">8 495 223-22-22</a><span class="hdr__hours">Ежедневно: с 8:00 до 23:00</span></div>
    <a class="btn btn--primary hdr__cta" href="#zapis">ЗАПИСАТЬСЯ</a>
    <div class="hdr__icons">
      <button class="hdr__icon js-search-toggle" type="button" aria-label="Поиск" aria-expanded="false" aria-controls="search-panel"><svg width="18" height="18" viewBox="0 0 18 18" fill="none" aria-hidden="true"><path d="M13.875 8.25C13.875 11.3566 11.3566 13.875 8.25 13.875C5.1434 13.875 2.625 11.3566 2.625 8.25C2.625 5.1434 5.1434 2.625 8.25 2.625C11.3566 2.625 13.875 5.1434 13.875 8.25Z" stroke="#fff" stroke-width="1.125"/><path d="M12.375 12.375L15.75 15.75" stroke="#fff" stroke-width="1.125" stroke-linecap="round"/></svg></button>
      <a class="hdr__icon" href="tel:+74952232222" aria-label="Позвонить"><svg width="18" height="18" viewBox="0 0 18 18" fill="none" aria-hidden="true"><path d="M4.95 8.1C6.03584 10.2314 7.76865 11.9642 9.9 13.05L11.55 11.4C11.775 11.175 12.075 11.1 12.3 11.25C13.125 11.55 14.025 11.7 15 11.7C15.45 11.7 15.75 12 15.75 12.45V15C15.75 15.45 15.45 15.75 15 15.75C11.6185 15.75 8.37548 14.4067 5.98439 12.0156C3.5933 9.62452 2.25 6.38151 2.25 3C2.25 2.55 2.55 2.25 3 2.25H5.625C6.075 2.25 6.375 2.55 6.375 3C6.375 3.975 6.525 4.875 6.825 5.7C6.9 5.925 6.825 6.225 6.675 6.45L4.95 8.1Z" fill="#fff"/></svg></a>
      <a class="hdr__icon" href="#zapis" aria-label="Записаться"><svg width="18" height="18" viewBox="0 0 18 18" fill="none" aria-hidden="true"><path d="M12.75 2.25C13.0833 1.92734 13.5301 1.74861 13.9941 1.75238C14.458 1.75614 14.9018 1.94211 15.2299 2.27015C15.5579 2.5982 15.7439 3.04205 15.7476 3.50597C15.7514 3.96988 15.5727 4.41669 15.25 4.75L5.625 14.375L2.25 15.75L3.625 12.375L12.75 2.25Z" stroke="#fff" stroke-width="1.125" stroke-linecap="round" stroke-linejoin="round"/><path d="M11.25 3.75L14.25 6.75" stroke="#fff" stroke-width="1.125" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
      <button class="hdr__icon js-menu" type="button" aria-label="Меню" aria-expanded="false"><span class="hdr__burger"><i></i><i></i><i></i></span></button>
    </div>
  </div>
  <div class="hdr__veil js-veil"></div>
  {search_drop()}
</header>'''


def hero():
    lines = ["Клиника пластической хирургии", "и косметологии"]
    title = "".join(f'<span class="ln"><span style="--i:{i}">{e(l)}</span></span>' for i, l in enumerate(lines))
    promos = [
        ("promo1", "RF-лифтинг Morpheus 8", "со скидкой до 50%", R["novost"]),
        ("promo2", "Композитный SMAS-лифтинг", "со скидкой 50%", R["novost"]),
        ("promo1", "Блефаропластика «под ключ»", "от 63 250 ₽", R["blefaroplastika"]),
    ]
    items = "".join(f'<a class="promo__item" href="{href}"><img src="/assets/img/{p}.webp" alt="" width="80" height="100"><span>{e(a)}<br><b>{e(b)}</b></span></a>' for p, a, b, href in promos)
    return f'''<div class="hero-band">
<section class="hero" id="top">
  <div class="hero__media js-parallax">
    <picture>
      <source media="(min-width: 768px)" srcset="/assets/img/hero-1280.webp 1440w, /assets/img/hero.webp 2400w" sizes="100vw">
      <img src="/assets/img/hero-m.webp" alt="" width="2400" height="1300" fetchpriority="high">
    </picture>
  </div>
  <div class="hero__shade"></div>
  <div class="hero__inner wrap">
    <div class="hero__text">
      <h1 class="h1 hero__title">{title}</h1>
      <p class="bl hero__sub rise" style="--i:2">Высшие стандарты лечения, диагностики <br>и обслуживания пациентов</p>
      <a class="btn btn--primary hero__cta rise" style="--i:3" href="#zapis">Записаться на бесплатную консультацию</a>
    </div>
  </div>
</section>
<div class="promo rise js-carousel" style="--i:5" id="akcii">
  <div class="promo__head"><h2 class="h4">Акции</h2>{snav("Акции")}</div>
  <div class="promo__list track js-track">{items}</div>
</div>
</div>'''


def stats():
    cards = "".join(f'''<div class="stat js-reveal" style="--i:{i}">
      <div class="stat__num js-count" data-count="{n}" data-suffix="{suf}">{e(num)}</div>
      <div class="stat__body"><div class="h2 stat__title">{e(t)}</div><p class="b">{e(d)}</p></div>
    </div>''' for i, (num, n, suf, t, d) in enumerate(STATS))
    return f'''<section class="sec-line">
  <div class="stats wrap js-dots-src" data-dots-src="stats">{cards}</div>
  <div class="dots dots--stats js-dots" data-dots="stats"></div>
</section>'''


def awards():
    items = "".join(f'''<div class="award js-reveal" style="--i:{i}">
      <div class="award__icon"><img src="/assets/img/{img}.webp" alt="" loading="lazy"></div>
      <div class="award__card"><p class="bl">{e(t)}</p><a class="btn btn--micro" href="{R['licenzii']}">Подробнее</a></div>
    </div>''' for i, (img, t) in enumerate(AWARDS))
    return f'''<section class="sec-line">
  <div class="awards wrap">{items}</div>
  <div class="awards__more wrap"><a class="btn btn--secondary js-reveal" href="{R['licenzii']}">Все награды клиники</a></div>
</section>'''


def dirs():
    cards = []
    for i, (img, title, desc, chips) in enumerate(DIRS):
        ch = "".join(f'<a class="chip" href="{by_label(c)}">{e(c)}{ARR}</a>' for c in chips)
        if len(chips) > 4:
            ch += f'<span class="chip chip--more">ещё {len(chips) - 4}</span>'
        cards.append(f'''<article class="dir js-reveal" style="--i:{i % 2}">
      <div class="dir__photo"><img src="/assets/img/{img}.webp" alt="" loading="lazy" width="300" height="432"></div>
      <div class="dir__body">
        <div class="dir__top">
          <div class="dir__text"><h3 class="h3">{e(title)}</h3><p class="b clamp2">{e(desc)}</p></div>
          <div class="chips">{ch}</div>
        </div>
        <a class="btn btn--secondary dir__btn" href="{by_label(title)}">Подробнее</a>
      </div>
    </article>''')
    return f'''<section class="sec-line">
  <div class="dirs wrap js-dots-src" data-dots-src="dirs">{"".join(cards)}</div>
  <div class="dots dots--dirs js-dots" data-dots="dirs"></div>
</section>'''


def doctors():
    cards = []
    for i, (name, exp, role, revs, metro, mcls, chips, plus, award, chip_m, more_m) in enumerate(DOCS):
        n = i + 1
        ch = "".join(f'<a class="chip{" chip--m" if c == chip_m else ""}" href="{by_label(c)}">{e(c)}{ARR}</a>' for c in chips)
        if plus:
            ch += f'<span class="chip">{plus}</span>'
        ch += f'<span class="chip chip--more">{e(more_m)}</span>'
        cards.append(f'''<article class="doc js-reveal" style="--i:{i % 2}">
      <div class="doc__side">
        <div class="doc__photo"><picture><source media="(max-width: 767px)" srcset="/assets/img/mdoc{n}.webp"><img src="/assets/img/doc{n}.webp" alt="{e(name)}" loading="lazy" width="300" height="360"></picture></div>
        <a class="btn btn--primary" href="#zapis">Записаться на прием</a>
        <a class="btn btn--secondary doc__more" href="{R['vrach']}">Подробнее</a>
      </div>
      <div class="doc__body">
        <div class="doc__head">
          <span class="doc__exp"><img src="/assets/icons/trophy.svg" alt="" width="20" height="20">{e(exp)}</span>
          <div class="doc__names"><h3 class="h4">{e(name)}</h3><p class="b muted doc__role">{e(role)}</p></div>
          <a class="btn btn--secondary doc__reviews" href="{R['otzyvy']}">{e(revs)} {ARR}</a>
          <span class="doc__metro"><i class="metro metro--{mcls}"></i>м.{NB}{e(metro)}</span>
        </div>
        <div class="chips doc__chips">{ch}</div>
        <div class="doc__award"><img src="/assets/img/laurel-l.webp" alt=""><p>{e(award)}</p><img src="/assets/img/laurel-r.webp" alt=""></div>
      </div>
    </article>''')
    return f'''<section class="sec-line js-carousel" id="vrachi">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Врачи</h2><div class="docs-nav">{snav("Врачи")}</div></div>
  <div class="docs wrap js-track">{"".join(cards)}</div>
  <div class="sec-btn wrap"><a class="btn btn--secondary" href="{R['vrachi']}">Показать всех врачей</a></div>
</section>'''


def cases():
    items = []
    for i, (img, title, text, doc) in enumerate(CASES):
        items.append(f'''<article class="case">
      <div class="cmp js-compare" tabindex="0" role="slider" aria-label="Сравнение: до и после" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50">
        <img src="/assets/img/{img}-after.webp" alt="После" loading="lazy">
        <img class="cmp__before" src="/assets/img/{img}-before.webp" alt="До" loading="lazy">
        <span class="cmp__tag cmp__tag--b">до</span><span class="cmp__tag cmp__tag--a">после</span>
        <span class="cmp__line"></span><span class="cmp__knob">{KNOB}</span>
      </div>
      <div class="case__body">
        <h3 class="h4">{e(title)}</h3>
        <p class="b">{e(text)}</p>
        <div class="case__doc b"><span>Врач:</span><a class="link" href="{R['vrach']}">{e(doc)} {ARR}</a></div>
      </div>
    </article>''')
    return f'''<section class="sec-line js-carousel">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Примеры работ</h2>{snav("Примеры работ")}</div>
  <div class="track cases js-track">{"".join(items)}</div>
  <div class="sec-btn wrap"><a class="btn btn--secondary" href="{R['keisy']}">Показать все кейсы</a></div>
</section>'''


def reviews():
    quote = '<img class="rev__quote" src="/assets/icons/quote.svg" alt="" width="60" height="48">'
    items = "".join(f'''<article class="rev">
      <div class="rev__author"><span class="rev__init">{a}</span><div class="rev__name"><h3 class="h4">{e(n)}</h3><span class="cap muted">{e(d)}</span></div>{quote}</div>
      <span class="rev__proc">{e(p)}</span>
      <p class="b rev__text">{e(t)}</p>
      <button class="lbl rev__more link js-expand" type="button" aria-expanded="false"><span class="rev__more-open">Читать полностью</span><span class="rev__more-close">Свернуть</span></button>
      <div class="rev__doc b"><span class="muted">Врач:</span><b class="lbl">{e(doc)}</b></div>
    </article>''' for a, n, d, p, t, doc in REVIEWS)
    trust = "".join(f'<li class="js-reveal" style="--i:{i}"><img src="/assets/img/{img}.webp" alt="" loading="lazy">{e(t)}</li>' for i, (img, t) in enumerate(TRUST))
    return f'''<section class="reviews js-carousel">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Отзывы</h2>{snav("Отзывы")}</div>
  <div class="track revs js-track">{items}</div>
  <ul class="trust wrap">{trust}</ul>
  <div class="sec-btn wrap"><a class="btn btn--secondary" href="{R['otzyvy']}">Все отзывы</a></div>
</section>'''


def cta():
    return f'''<section class="cta sec-line" id="zapis">
  <div class="cta__photo js-reveal js-reveal--fade"><picture><source media="(max-width: 767px)" srcset="/assets/img/cta-m.webp"><img src="/assets/img/cta.webp" alt="Консультация в ОН КЛИНИК" loading="lazy" width="960" height="854"></picture></div>
  <form class="cta__form js-form" novalidate>
    <div class="cta__head"><h2 class="h2 js-reveal">Записаться на консультацию</h2><p class="bl js-reveal" style="--i:1">Запишитесь на бесплатную консультацию — администратор свяжется с{NB}вами</p></div>
    <div class="fields">
      <label class="field"><input name="name" type="text" placeholder="Имя*" autocomplete="name" required></label>
      <label class="field"><input class="js-phone" name="phone" type="tel" placeholder="+7 (999) 123-45-67" autocomplete="tel" inputmode="tel" required></label>
      <label class="field"><input name="email" type="email" placeholder="Email*" autocomplete="email" required></label>
    </div>
    <label class="consent-check">
      <input class="js-consent" type="checkbox" name="consent" required>
      <span>Я даю согласие на{NB}<a href="{R['pacientam']}">обработку персональных данных</a></span>
    </label>
    <button class="btn btn--primary btn--block" type="submit">Записаться</button>
    <div class="form-note-wrap" aria-live="polite">
      <p class="b form-note form-note--ok js-form-ok" hidden>Заявка отправлена! Администратор свяжется с вами в ближайшее время.</p>
      <p class="b form-note form-note--err js-form-err" hidden>Проверьте обязательные поля, телефон и согласие на обработку персональных данных.</p>
    </div>
  </form>
</section>'''


def licenses():
    items = "".join(f'<button class="lic js-zoom" type="button" data-zoom="/assets/img/license.webp" aria-label="Открыть лицензию"><img src="/assets/img/license.webp" alt="Лицензия" loading="lazy" width="312" height="441"></button>' for _ in range(5))
    return f'''<section class="sec-line lics-wrap js-carousel">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Лицензии</h2>{snav("Лицензии")}</div>
  <div class="track lics js-track">{items}</div>
  <div class="sec-btn wrap"><a class="btn btn--secondary" href="{R['licenzii']}">Все лицензии</a></div>
</section>
<div class="lightbox js-lightbox" aria-hidden="true"><img src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt="Лицензия"><button class="lightbox__close" type="button" aria-label="Закрыть">×</button></div>'''


def addresses():
    tabs = ['<button class="tab is-on js-tab" type="button" data-tab="all">Все клиники</button>'] + [
        f'<button class="tab js-tab" type="button" data-tab="{k}">{e(CLINICS[k]["tab"])}</button>' for k in TAB_ORDER]
    imgs = "".join(
        f'<img class="map__img map__img--d{" is-on" if k == "all" else ""} js-map" data-map="{k}" src="/assets/img/map-{k}.webp" alt="" loading="lazy">'
        f'<img class="map__img map__img--m{" is-on" if k == "all" else ""} js-map" data-map="{k}" src="/assets/img/map-m-{k}.webp" alt="" loading="lazy">'
        for k in ["all"] + TAB_ORDER)
    pins = []
    for i, k in enumerate(["arb", "cvet", "park", "tag"]):
        c = CLINICS[k]
        big = " pin--big" if c.get("big") else ""
        pins.append(f'<button class="pin is-on{big} js-pin" type="button" data-pin="{k}" data-view="all" style="--x:{c["d"][0]}%;--y:{c["d"][1]}%;--mx:{c["m"][0]}%;--my:{c["m"][1]}%;--i:{i}"><span class="pin__dot"></span><span class="pin__label">{e(c["label"])}</span></button>')
    for k in TAB_ORDER:
        pins.append(f'<span class="pin pin--big" data-view="{k}" style="--x:50%;--y:50%;--mx:50%;--my:50%"><span class="pin__dot"></span></span>')
    cards = []
    for k in TAB_ORDER:
        c = CLINICS[k]
        on = " is-on" if k == "tag" else ""
        cards.append(f'''<div class="mcard{on} js-mcard" data-clinic="{k}" style="--x:52.22%">
      <img class="mcard__photo" src="/assets/img/clinic-{k}.webp" alt="" loading="lazy"><a class="mcard__title" href="{R['klinika']}">{e(c["title"])}</a>
      <p class="mcard__row muted">{e(c["metro"])}</p><p class="mcard__row">{e(c["addr"])}</p><p class="mcard__row">{e(c["hours"])}</p>
      <a class="btn btn--primary btn--sm" href="#zapis">Записаться в этот филиал</a></div>''')
    return f'''<section class="addr sec-line js-map-root" id="adresa">
  <div class="sec-head wrap"><h2 class="h2 js-reveal">Адреса клиник</h2></div>
  <div class="wrap">
    <p class="b addr__city-m">г.{NB}Москва</p>
    <div class="tabs"><span class="tabs__city">г.{NB}Москва</span><div class="tabs__list" role="tablist">{"".join(tabs)}</div></div>
    <div class="addr__stage js-map-stage is-all">
      <div class="map js-reveal js-reveal--fade">{imgs}{"".join(pins)}<button class="map__back js-map-back" type="button" data-tab="all">←{NB}{NB}Все клиники</button></div>
      {"".join(cards)}
    </div>
  </div>
</section>'''


def footer():
    cols = "".join(f'''<div class="fcol{" is-open" if i == 0 else ""}">
      <button class="fcol__title js-acc" type="button">{e(t)}{CHEV}</button>
      <div class="fcol__list"><div>{"".join(f'<a href="{by_label(x)}">{e(x)}</a>' for x in links)}</div></div>
    </div>''' for i, (t, links) in enumerate(FOOTER))
    return f'''<footer class="ftr">
  <div class="ftr__top">
    <div class="ftr__cols">{cols}</div>
    <div class="ftr__contact">
      <a class="ftr__phone ftr__phone-d" href="tel:+74952232222">8 495 223-22-22</a>
      <a class="ftr__phone ftr__phone-m" href="tel:+74952232222">+7 (495) 223-22-22</a>
      <p class="ftr__hours">Приём звонков с 8:00 до 23:00</p>
      <a class="btn btn--primary" href="#zapis">Записаться сейчас</a>
      <p class="ftr__note">«ОН КЛИНИК на Цветном бульваре», «ОН КЛИНИК на Таганской» — с Пн по Вс с 8:00 до 21:00</p>
      <p class="ftr__note">«ОН КЛИНИК на Новом Арбате», «ОН КЛИНИК на Парке Культуры» — с 09:00 до 21:00</p>
      <div class="ftr__social"><span>Мы в соцсетях</span><div><a href="#" aria-label="Telegram"><img src="/assets/icons/tg.svg" alt="" width="40" height="40"></a><a href="#" aria-label="MAX"><img src="/assets/icons/max.svg" alt="" width="40" height="40"></a></div></div>
    </div>
  </div>
  <div class="ftr__bottom">
    <div class="ftr__legal">
      <p>© Он Клиник, 1995–2026</p>
      <p>Материалы сайта являются собственностью ООО «Он Клиник», любое их использование без указания источника запрещено.</p>
      <p>Имеются противопоказания. Необходимо проконсультироваться со специалистом.</p>
    </div>
  </div>
</footer>'''


def page():
    import layout as S
    body = "\n".join([header(), '<main class="page">', hero(), stats(), awards(), dirs(), doctors(), cases(), reviews(), cta(), licenses(), addresses(), "</main>", footer()])
    return S.doc("ОН КЛИНИК — клиника пластической хирургии и косметологии", body,
                 desc="Тестовая Главная ОН КЛИНИК: вёрстка по макету с анимациями.",
                 preload=("/assets/img/hero-1280.webp 1440w, /assets/img/hero.webp 2400w", "100vw"))


if __name__ == "__main__":
    (ROOT / "index.html").write_text(page(), encoding="utf-8")
    print("index.html", len(page()) // 1024, "KB")
