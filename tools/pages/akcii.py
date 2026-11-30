#!/usr/bin/env python3
"""Акции — список: макеты «ТЕСТ A-2 · Акции — список…» (1920) и «Акции — список — 390 (mobile)». Собрать: python3 tools/pages/akcii.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import _news as N  # noqa: E402
import layout as S  # noqa: E402
from build import e  # noqa: E402
from routes import R  # noqa: E402

SLUG = "akcii"
LEAD_D = "Действующие предложения клиники. Цены и сроки — с сайта ОН КЛИНИК."
LEAD_M = "Действующие предложения клиник"  # так в макете 390
SPECIAL = [("🎂 Скидка ко дню рождения", "−15% на любую процедуру в течение 14 дней до и после даты рождения", "Получить скидку"),
           ("Подарочный сертификат", "Номинал 10 000, 25 000 или 50 000 ₽. Действует год на все услуги клиники", "Купить сертификат")]
HINT = ("Намекнуть на подарок", "Соберите пожелание и отправьте ссылку близким — они увидят, что вам подарить", "Намекнуть")
DIRS = [("plastika", "Пластическая хирургия"), ("kosmetologiya", "Косметология"), ("trihologiya", "Трихология")]
CLINICS = ["Все клиники", "Таганская", "Новый Арбат", "Цветной бульвар", "Парк культуры"]
T = "до 30 сентября"
# фото, срок, скидка, заголовок, что входит, цена, старая цена
PROMOS = {
    "plastika": [
        ("p01", T, "−50%", "Уникальное предложение", "На все пластические операции*", "Скидка 50%", None),
        ("p02", T, "−50%", "Композитный SMAS-лифтинг", "Без отёков и долгой реабилитации", "Скидка 50%", None),
        ("p03", None, "−50%", "Маммопластика", "Увеличение, уменьшение или подтяжка груди", "Скидка 50%", None),
        ("p04", None, "−50%", "Блефаропластика", "Омоложение ваших глаз", "от 63 250 ₽", "126 500 ₽"),
        ("p05", T, "−50%", "Азиатская блефаропластика", None, "от 64 640 ₽", "129 280 ₽"),
        ("p06", None, "−50%", "Ринопластика", "Пластика носа от 3-х часов", "Скидка 50%", None),
        ("p07", None, "−50%", "Липосакция одной зоны", "Зона 10×10", "Скидка 50%", None),
        ("p08", None, "до −50%", "Липофилинг", "Разные зоны лица и тела", "Скидка до 50%", None),
        ("p09", T, None, "Приём пластического хирурга", "Индивидуальный план преображения", "Бесплатно", None),
    ],
    "kosmetologiya": [
        ("p10", T, None, "Процедура в подарок", "При покупке аппаратного курса лечения", "1 процедура в подарок", None),
        ("p11", T, "−20%", "Минус размер за курс", "Программа по снижению веса", "Скидка 20%", None),
        ("p12", T, None, "Бесплатный приём косметолога", "Для первичных пациентов при проведении косметологических процедур", "Бесплатно", None),
        ("p13", T, "−20%", "Биоревитализация и мезотерапия", None, "Скидка 20%", None),
        ("p14", None, "−40%", "Безоперационный SMAS-лифтинг", "На аппарате Ультраформер", "Скидка 40%", None),
        ("p15", None, "до −50%", "RF-лифтинг Morpheus 8", "Кожа лица и тела", "Скидка до 50%", None),
        ("p16", None, "до −25%", "Фотоомоложение", "Кожа лица, шеи, декольте, рук", "Скидка до 25%", None),
        ("p17", T, "−50%", "Фотоэпиляция от двух зон", None, "Скидка 50%", None),
        ("p18", T, "до −40%", "Плазмолифтинг кожи лица", None, "Скидка до 40%", None),
        ("p19", T, None, "Омоложение Heleo 4", "«Всё лицо» — 7 480 ₽, «лицо + шея» — 9 090 ₽", "от 7 480 ₽", None),
        ("p20", T, "−30%", "Сияющая кожа: чистка лица", "Комбинированная чистка кожи лица, шеи, декольте", "6 440 ₽", "9 200 ₽"),
        ("p21", T, "−40%", "Лазерная шлифовка кожи", None, "Скидка 40%", None),
    ],
    "trihologiya": [
        ("p22", None, "−35%", "Выпадают волосы?", "Приём трихолога + плазмотерапия", "Скидка 35%", None),
    ],
}


def promo(i, img, term, disc, title, desc, price, old):
    href = R["novost"]  # акции «Грудь под ключ» в этом списке нет — все карточки ведут на детальную страницу акции
    badges = (f'<span class="nw-badge">{e(term)}</span>' if term else "") + (f'<span class="nw-badge nw-badge--dark">{e(disc)}</span>' if disc else "")
    desc_html = f'<p class="nw-promo__desc">{e(desc)}</p>' if desc else ""
    old_html = f'<s>{e(old)}</s>' if old else ""
    return f'''<article class="nw-promo" data-reveal style="--i:{i % 3}">
      <a class="nw-promo__photo" href="{href}" tabindex="-1" aria-hidden="true"><img src="/assets/img/{SLUG}/{img}-600.webp" srcset="/assets/img/{SLUG}/{img}-600.webp 600w, /assets/img/{SLUG}/{img}.webp 1160w" sizes="(max-width: 767px) 300px, (max-width: 1199px) 50vw, 580px" alt="" loading="lazy" width="580" height="326"></a>
      <div class="nw-promo__body">
        <div class="nw-badges">{badges}</div>
        <h3 class="h4 nw-promo__title"><a href="{href}">{e(title)}</a></h3>
        {desc_html}
        <p class="nw-promo__price"><b>{e(price)}</b>{old_html}</p>
        <a class="btn btn--secondary nw-promo__btn" href="{href}">Подробнее об акции</a>
      </div>
    </article>'''


def special():
    cards = "".join(f'''<article class="nw-spec" data-reveal style="--i:{i}">
      <div class="nw-spec__text"><h3 class="h4">{e(t)}</h3><p class="b nw-spec__desc">{e(d)}</p></div>
      <a class="btn btn--secondary nw-spec__btn" href="#">{e(b)}</a>
    </article>''' for i, (t, d, b) in enumerate(SPECIAL))
    t, d, b = HINT
    cards += f'''<article class="nw-spec nw-spec--photo" data-reveal style="--i:2">
      <img class="nw-spec__bg" src="/assets/img/{SLUG}/special.webp" alt="" loading="lazy" width="1160" height="492">
      <div class="nw-spec__glass">
        <div class="nw-spec__text"><h3 class="h4">{e(t)}</h3><p class="b nw-spec__desc">{e(d)}</p></div>
        <a class="btn btn--secondary nw-spec__btn" href="#">{e(b)}</a>
      </div>
    </article>'''
    return f'''<section class="nw-sec nw-sec--spec" data-carousel>
  <div class="nw-sec__head wrap"><h2 class="nw-h44" data-reveal>Особые предложения</h2>{N.snav("Особые предложения")}</div>
  <div class="nw-spec-grid" data-track>{cards}</div>
</section>'''


def filters():
    dirs = [("all", "Все")] + DIRS
    d_chips = "".join(f'<button class="nw-chip{" is-on" if k == "all" else ""}" type="button" data-dir-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(n)}</button>' for k, n in dirs)
    c_chips = "".join(f'<button class="nw-chip" type="button">{e(n)}</button>' for n in CLINICS)  # к каким клиникам относятся акции, в макете не указано
    return f'''<section class="nw-sec nw-filters">
  <div class="nw-filter"><span class="nw-filter__label">Направление</span><div class="nw-filter__chips" data-track>{d_chips}</div></div>
  <div class="nw-filter"><span class="nw-filter__label">Клиника</span><div class="nw-filter__chips" data-track>{c_chips}</div></div>
</section>'''


def direction(key, name):
    items = PROMOS[key]
    cards = "".join(promo(i, *p) for i, p in enumerate(items))
    nav = N.snav(name) if len(items) > 1 else ""
    return f'''<section class="nw-sec nw-sec--dir" data-dir="{key}" data-carousel>
  <div class="nw-sec__head nw-sec__head--rule wrap"><h2 class="nw-h44" data-reveal>{e(name)}</h2>{nav}</div>
  <div class="nw-promo-grid" data-track>{cards}</div>
</section>'''


def final():
    return '''<section class="nw-sec nw-final wrap">
  <h2 class="h3" data-reveal>Не выбрали акцию?</h2>
  <p class="b nw-final__text" data-reveal style="--i:1">Хирург бесплатно разберёт задачу и подскажет, какое предложение подойдёт именно вам.</p>
  <a class="btn btn--primary nw-final__btn" href="#zapis" data-reveal style="--i:2">ЗАПИСАТЬСЯ НА КОНСУЛЬТАЦИЮ</a>
</section>'''


def build():
    lead_m = f'<p class="bl phead__lead nw-lead-m">{e(LEAD_M)}</p>'
    content = "\n".join([
        S.phead("Акции", [("акции", None)], lead=LEAD_D, extra=lead_m),
        special(), filters(), *(direction(k, n) for k, n in DIRS), final(),
    ])
    return f"{SLUG}.html", S.page("Акции — ОН КЛИНИК", content, css=N.CSS, js=["js/news.js"], main_class="nw nw--akcii",
                                  desc="Акции и специальные предложения ОН КЛИНИК.")


if __name__ == "__main__":
    N.save(build)
