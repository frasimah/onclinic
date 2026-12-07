#!/usr/bin/env python3
"""Кейсы — список. Макет «Кейсы — 1920» (2964:23244) / «Кейсы — 390 (mobile)» (3554:24797).
Собрать: python3 tools/pages/keisy.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as B  # noqa: E402
import layout as S  # noqa: E402
import _cases as C  # noqa: E402
from build import e  # noqa: E402

SLUG = "keisy"
LEAD = "Работы наших хирургов и косметологов. Все фотографии публикуются с письменного согласия пациента, без ретуши и без изменения ракурса между кадрами «до» и «после»."
TAGS = ["Липосакция", "Лазерное омоложение SmartXide", "Риносептопластика", "Пластика шеи",
        "SMAS-лифтинг (Ultraformer III)", "Липоскульптура", "Абдоминопластика", "Липофилинг"]
EXTRA_TAGS = ["Маммопластика", "Блефаропластика", "Фейслифтинг", "Отопластика", "Подтяжка груди",
              "Контурная пластика", "Биоревитализация", "RF-лифтинг Morpheus 8", "Интимная пластика", "Ментопластика"]
# порядок карточек — как в макете (3 ряда по 3); на телефоне видно 3, в две колонки — 8, остальные по «Показать ещё»
ORDER = ["c1", "c2", "c3", "c2", "c3", "c1", "c3", "c1", "c2"]
NOTICE = "Результат индивидуален и зависит от исходных данных, возраста и особенностей организма. Имеются противопоказания, необходима консультация специалиста."

CARET = ('<svg class="kselect__caret" viewBox="0 0 20 20" aria-hidden="true">'
         '<path d="M6.714 7H13.2851C13.5022 7 13.6756 7.06495 13.8054 7.19485C13.9351 7.32475 14 7.47665 14 7.65057C14 7.70746 13.9917 7.7649 13.9752 7.82287C13.9593 7.88138 13.9348 7.93908 13.9018 7.99598L10.599 12.6997C10.5223 12.7995 10.4344 12.8747 10.3353 12.9251C10.2368 12.975 10.125 13 10 13C9.87495 13 9.76318 12.975 9.66468 12.9251C9.56617 12.8752 9.47829 12.8001 9.40102 12.6997L6.09821 7.99517C6.06577 7.93881 6.04129 7.88138 6.02477 7.82287C6.00826 7.7649 6 7.70746 6 7.65057C6 7.47719 6.06488 7.32528 6.19465 7.19485C6.32441 7.06442 6.49753 6.99947 6.714 7Z" fill="#101010"/></svg>')
ALERT = ('<svg class="knotice__ico" viewBox="0 0 28 28" aria-hidden="true"><circle cx="14" cy="14" r="14" fill="#595656"/>'
         '<path d="M14.8824 16.1972H13.1176L12.7647 10.4507V8H15.2353V10.4507L14.8824 16.1972ZM14 20C13.5647 20 13.2059 19.8704 12.9235 19.6113C12.6412 19.3408 12.5 19.0085 12.5 18.6141C12.5 18.2197 12.6412 17.8873 12.9235 17.6169C13.2059 17.3465 13.5647 17.2113 14 17.2113C14.4353 17.2113 14.7941 17.3465 15.0765 17.6169C15.3588 17.8873 15.5 18.2197 15.5 18.6141C15.5 19.0085 15.3588 19.3408 15.0765 19.6113C14.7941 19.8704 14.4353 20 14 20Z" fill="#fff"/></svg>')


def filters():
    all_tags = TAGS + EXTRA_TAGS
    opts = "".join(f'<option value="{i + 1}">{e(t)}</option>' for i, t in enumerate(all_tags))
    tags = "".join(
        f'<li{"" if i < len(TAGS) else " class=\"ktag-item--extra\""}><button class="ktag js-ktag" type="button" data-ktag="{i + 1}" aria-pressed="false"># {e(t)}</button></li>'
        for i, t in enumerate(all_tags)
    )
    return f'''<div class="kfilter wrap js-kfilter">
  <label class="b kfilter__label" for="kdir">Направление услуги</label>
  <div class="kselect"><select id="kdir" class="b js-kselect"><option value="">Все</option>{opts}</select>{CARET}</div>
</div>
<div class="wrap"><hr class="krule"></div>
<ul class="ktags track wrap js-ktags">{tags}<li><button class="ktag ktag--more js-ktags-more" type="button" aria-expanded="false" data-open="+10" data-close="Свернуть">+10</button></li></ul>'''


def grid():
    cards = "".join(C.card(k, i, extra=("is-extra is-extra-t" if i == 8 else "is-extra" if i >= 3 else "")) for i, k in enumerate(ORDER))
    return f'''<section class="kgrid wrap js-kgrid"><h2 class="sr-only">Список кейсов</h2>{cards}</section>
<div class="kmore wrap"><button class="btn btn--secondary js-kmore" type="button">Показать ещё</button></div>
<div class="knotice-wrap wrap"><p class="knotice">{ALERT}<span>{e(NOTICE)}</span></p></div>'''


def build():
    content = "\n".join([
        S.phead("Кейсы", [("кейсы", None)], lead=LEAD),
        filters(),
        grid(),
        B.addresses(),
    ])
    return f"{SLUG}.html", S.page("Кейсы — ОН КЛИНИК", content, css=["css/cases.css"], js=["js/cases.js"],
                                  main_class="page--keisy", desc="Кейсы ОН КЛИНИК: фото до и после.")


if __name__ == "__main__":
    name, html = build()
    (Path(__file__).resolve().parent.parent.parent / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
