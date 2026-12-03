#!/usr/bin/env python3
"""Клиника / ОН Клиник на Таганской. Тексты — дословно из макета «… — 1920» / «… — 390 (mobile)».
Собрать: python3 tools/pages/klinika-taganskaya.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import _places as P  # noqa: E402
import build as B  # noqa: E402
import layout as S  # noqa: E402
from build import NB, e, snav  # noqa: E402
from routes import R  # noqa: E402

SLUG = "klinika-taganskaya"
LEAD = "Клиника пластической хирургии и косметологии с собственной операционной и стационаром в центре Москвы."
ROUTE = "Станции «Таганская» (Кольцевая и Таганско-Краснопресненская линии) и «Марксистская» (Калининская линия) — обе в пешей доступности от клиники."
CONTACTS = [
    ("Адрес", f"Москва, ул.{NB}Воронцовская, д.{NB}8, стр.{NB}6\nи д.{NB}11/14, стр.{NB}9"),
    ("Метро", "Таганская, Марксистская"),
    ("Часы работы", "8:00 — 21:00, ежедневно"),
    ("Телефоны", "+7 (495) 223-22-22 (многоканальный)\n+7 (495) 228-25-26"),
    ("Специализация", "Пластическая хирургия · Косметология · Стационар"),
    ("Юридическое лицо", "ООО «Он Клиник Таганка», 109044, Москва"),
]
FACILITIES = [
    ("fac-oper.webp", "Собственная операционная", "Оперируем у себя, без аренды сторонних площадок — это сокращает срок ожидания и снимает вопрос совместимости оборудования."),
    ("fac-stac.webp", "Стационар", "Палаты для пребывания после операции под наблюдением врача и медсестры."),
    (None, "Кабинеты косметологии", "Инъекционные, аппаратные и лазерные процедуры — в том же здании, где ведёт приём хирург."),
    ("fac-reab.webp", "Реабилитация", "Кислородная камера, TECAR-терапия и микротоки для восстановления после вмешательств."),
]
EQUIPMENT = [
    ("eq-o2.webp", "Камера кислородная O2one-H810 MEDIconet", "Нормобарическая оксигенотерапия — насыщение крови и тканей кислородом, ускоряет восстановление после операции."),
    ("eq-rshock.webp", "Аппарат для диатермии «RSHOCK»", "TENS и импульсная контактная TECAR-терапия для купирования боли и восстановления мышц и суставов."),
    (None, "Платформа ROBOLEX", "Пять технологий: RF-лифтинг, лазерный липолиз, вибровакуумная терапия, ультразвук и миостимуляция."),
    (None, "Аппарат микротоковой терапии Е-1000 Bio-Ultimate", "Технология Suzuki Sequencing с двухканальным интерференционным воздействием для омоложения кожи лица."),
]
# (картинка, вписать целиком?, подпись); None — в макете пустая плашка «логотип премии — от заказчика»
AWARDS = [
    ("aw-lotos.webp", True, "«Хрустальный лотос», 2025 — лучшая клиника пластической хирургии и косметологии"),
    ("aw-gracia.webp", True, "«Грация», 2025"),
    (None, False, "Diamond Beauty, 2025"),
    ("aw-mysurgeon.webp", False, "My Surgeon, 2025"),
    ("aw-kp.webp", False, "«Многопрофильная клиника года»"),
    ("aw-minzdrav.webp", True, "Почётные знаки Минздрава РФ"),
    ("aw-nasledie.webp", False, "«Наследие страны», 2019"),
    ("aw-horoshee.webp", False, "«Выбор пациентов»"),
    ("aw-kompaniya.webp", False, "«Компания года»"),
]
ABOUT = ["ОН КЛИНИК на Таганской — клиника пластической хирургии и косметологии с собственным стационаром. Здесь работают пластические хирурги с учёной степенью, оперблок и палаты дневного и круглосуточного пребывания, а также отделение аппаратной и инъекционной косметологии.",
         "Клиника принимает ежедневно с 8:00 до 21:00. Первичная консультация хирурга перед операцией — бесплатная. Расширенный текст для SEO — от заказчика."]
ADMIN = [
    ("adm1.webp", "Некрасова Ирина Евгеньевна", "Генеральный директор ООО «Он Клиник люкс», ООО «Он Клиник бейби», «Он Клиник Арбат», «Он Клиник Таганка», Директор ООО «Здоровье люкс»"),
    ("adm2.webp", "Кобец Владимир Владимирович", "Директор по развитию и контролю качества медицинской помощи"),
    ("adm3.webp", "Горячих Ольга Андреевна", 'Директор по маркетингу ООО "Он Клиник"'),
    ("adm4.webp", "Ланте Мария Сергеевна", "Заместитель генерального директора, руководитель отдела по работе со страховыми компаниями (ДМС), юридическими лицами"),
]
RULE = '<hr class="pl-rule">'


def hero():
    return f'''<section class="pl-hero wrap">
  {S.crumbs([("о клинике", "#"), ("наши клиники", R["kliniki"]), ("на таганской", None)])}
  <div class="pl-hero__grid pl-hero__grid--single">
    <div class="pl-hero__text">
      <h1 class="h1 pl-hero__title js-reveal">ОН КЛИНИК на Таганской</h1>
    </div>
    <div class="pl-hero__photo js-reveal js-reveal--fade">{P.img(SLUG, "hero.webp", "ОН Клиник на Таганской", 1500, 1000, lazy=False)}</div>
  </div>
</section>'''


def route():
    routes = [
        ("На метро", ROUTE),
        ("Пешком от метро", "Выход со станции «Таганская» (Кольцевая или Таганско-Краснопресненская линия) на улицу Большие Каменщики и Воронцовскую улицу — далее 4 минуты пешком вдоль Воронцовской до дома 8, стр. 6 и корпуса 11/14."),
        ("На автомобиле", "Заезд с Воронцовской улицы или Товарищеского переулка (рядом с Таганской площадью). Для пациентов клиники доступна городская парковка вдоль улицы."),
    ]
    tabs = "".join(
        f'<button class="pl-route__tab js-tab-btn{" is-on" if i == 0 else ""}" type="button" role="tab" id="route-tab-{i}" '
        f'aria-selected="{"true" if i == 0 else "false"}" aria-controls="route-panel-{i}">{t}</button>'
        for i, (t, _) in enumerate(routes)
    )
    panels = "".join(
        f'<div class="pl-route__text js-tab-panel" role="tabpanel" id="route-panel-{i}" aria-labelledby="route-tab-{i}"{"" if i == 0 else " hidden"}><p class="bl">{e(txt)}</p></div>'
        for i, (_, txt) in enumerate(routes)
    )
    return f'''<section class="sec-line pl-route js-tabs">
  {P.head("Как добраться")}
  <div class="wrap"><div class="pl-route__map js-reveal js-reveal--fade">
    {P.img(SLUG, "route-map.webp", "Схема проезда к ОН Клиник на Таганской", 2401, 827, mobile="route-map-m.webp")}
    <span class="pin pin--big is-on pl-route__pin" style="--x:50%;--y:50%;--mx:50%;--my:50%"><span class="pin__dot"></span></span>
    <a class="map__back is-on pl-route__back" href="{R['kliniki']}">←{NB}{NB}Все клиники</a>
  </div></div>
  <div class="wrap pl-route__body">
    <div class="pl-route__tabs" role="tablist">{tabs}</div>
    {panels}
  </div>
</section>'''


def contacts():
    def val(t, v):
        if t == "Телефоны":
            return "<br>".join(P.phone(x) for x in v.split("\n"))
        return P.br(v)
    items = "".join(f"<div><dt>{e(t)}</dt><dd>{val(t, v)}</dd></div>" for t, v in CONTACTS)
    return f'''<section class="sec-line">
  {P.head("Адрес и контакты")}
  <dl class="pl-contacts wrap">{items}</dl>
  <div class="wrap pl-contacts__cta"><a class="btn btn--primary js-reveal" href="#zapis">Записаться в клинику</a></div>
</section>'''


def cards(items, cls, link=None):
    out = []
    for i, (src, title, text) in enumerate(items):
        photo = P.img(SLUG, src, "", 856, 1220) if src else ""
        ph = "" if src else " pl-card__photo--ph"
        tag, attr = ("a", f' href="{link}"') if link else ("article", "")
        out.append(f'''<{tag} class="pl-card js-reveal"{attr} style="--i:{i % 4}">
      <div class="pl-card__photo{ph}">{photo}</div>
      <div class="pl-card__body"><h3 class="h4">{e(title)}</h3><p class="b muted">{e(text)}</p></div>
    </{tag}>''')
    return f'<div class="pl-cards {cls} js-track">{"".join(out)}</div>'


def facilities():
    return f'''<section class="sec-line pl-nosnav js-carousel">
  {P.head("Что есть в клинике", nav=True)}
  {cards(FACILITIES, "pl-fac")}
  <div class="sec-btn wrap pl-btn"><a class="btn btn--secondary" href="#karta"><span class="pl-d">3D-ТУР ПО КЛИНИКЕ</span><span class="pl-m">3d-тур по клинике</span></a></div>
</section>'''


def doctors():
    html = B.doctors()
    html = html.replace('<h2 class="h2 js-reveal">Врачи</h2>', '<h2 class="h2 js-reveal">Врачи клиники</h2>', 1)
    return html.replace('class="sec-line js-carousel" id="vrachi"', 'class="sec-line pl-docs js-carousel" id="vrachi"', 1)


def equipment():
    return f'''<section class="sec-line pl-nosnav js-carousel">
  {P.head("Оборудование клиники", nav=True)}
  {cards(EQUIPMENT, "pl-eqc", link=R["apparat"])}
</section>'''


def awards():
    items = []
    for i, (src, fit, cap) in enumerate(AWARDS):
        pic = P.img(SLUG, src, "", cls="is-fit" if fit else "") if src else ""
        items.append(f'''<figure class="pl-award js-reveal" style="--i:{i % 6}">
      <div class="pl-award__img{"" if src else " pl-award__img--ph"}">{pic}</div>
      <figcaption class="b muted">{e(cap)}</figcaption>
    </figure>''')
    return f'''<section class="sec-line pl-nosnav js-carousel">
  {P.head("Награды", nav=True)}
  <div class="pl-awards js-track">{"".join(items)}</div>
  <div class="sec-btn wrap pl-btn pl-btn--awards"><a class="btn btn--secondary" href="{R['licenzii']}">Все награды клиники</a></div>
</section>'''


def gallery():
    items = "".join(f'<div class="pl-gal__item js-reveal js-reveal--fade" style="--i:{i % 3}">{P.img(SLUG, f"gal{i + 1}.webp", "Фото ОН Клиник на Таганской", 1160, 774, mobile=f"gal{i + 1}-m.webp")}</div>' for i in range(6))
    return f'''<section class="sec-line pl-nosnav js-carousel">
  {P.head("Фотогалерея клиники", nav=True)}
  <div class="pl-gal js-track">{items}</div>
</section>'''


def licenses():
    html = B.licenses()
    html = html.replace('<h2 class="h2 js-reveal">Лицензии</h2>', '<h2 class="h2 js-reveal">Лицензии и сертификаты</h2>', 1)
    return html.replace('class="sec-line lics-wrap js-carousel"', 'class="sec-line lics-wrap pl-lics js-carousel"', 1)


def about():
    text = "".join(f"<p>{e(p)}</p>" for p in ABOUT)
    return f'''{RULE}
<section class="pl-about wrap">
  <h2 class="h2 js-reveal">О клинике<br>на Таганской</h2>
  <div class="b pl-about__text js-reveal" style="--i:1">{text}</div>
</section>
{RULE}'''


def admin():
    items = "".join(f'''<figure class="pl-adm__card">
      <div class="pl-adm__photo">{P.img(SLUG, src, name)}</div>
      <figcaption><h3 class="h4">{e(name)}</h3><p class="b muted">{e(role)}</p></figcaption>
    </figure>''' for src, name, role in ADMIN)
    return f'''<section class="sec-line pl-admin js-carousel">
  {P.head("Администрация клиники", nav=True)}
  <div class="pl-adm js-track">{items}</div>
</section>'''


def build():
    content = "\n".join([hero(), RULE, route(), contacts(), facilities(), doctors(), equipment(), awards(), gallery(),
                         licenses(), about(), admin(), B.addresses()])
    return f"{SLUG}.html", S.page("ОН Клиник на Таганской — ОН КЛИНИК", content, css=P.CSS, main_class="pl pl-tag",
                                  preload=f"assets/img/{SLUG}/hero.webp")


if __name__ == "__main__":
    P.write(SLUG, build()[1])
