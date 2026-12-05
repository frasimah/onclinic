#!/usr/bin/env python3
"""Раздел «Косметология». Тексты — дословно из макетов «Раздел / Косметология — 1920» / «— 390».
Собрать: python3 tools/pages/kosmetologiya.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _sections as X  # noqa: E402
from _sections import B, R, e, head, rule  # noqa: E402
from routes import by_label  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import layout as S  # noqa: E402

SLUG = "kosmetologiya"
IMG = f"/assets/img/{SLUG}"
ICO = f"/assets/icons/{SLUG}"

TOC = [("problemy", "Какие проблемы решает"), ("napravleniya", "Направления"), ("video", "Видео"), ("oborudovanie", "Оборудование"),
       ("kosmetologi", "Наши косметологи"), ("keisy", "Кейсы"), ("faq", "Вопрос-ответ")]

PROMOS = [("promo1", "Приём косметолога", "<b>бесплатно</b> для первичных пациентов"),
          ("promo2", "Биоревитализация и мезотерапия", "<b>со скидкой 20%</b>"),
          ("promo1", "Аппаратное омоложение HELEO4", "<b>от 7 480 ₽</b> за сеанс")]

LEAD = "Возможности современной косметологии практически безграничны"
PARAS = ["Без операций и опасной травматизации кожи специалисты решают самые сложные задачи по омоложению и коррекции внешности. Вы сможете выглядеть привлекательно в любом возрасте. К вашим услугам последние достижения в области эстетической медицины, наиболее эффективные антивозрастные методики и технологии преображения внешности. Косметологические процедуры подбираются под тип кожи каждого пациента с учётом возраста, пожеланий и состояния здоровья."]

PROBLEMS = [("Возрастные изменения лица", "Морщины, признаки гравитационного птоза, мешки под глазами"),
            ("Сухость и дряблость кожи", "Дряблость и сухость кожных покровов и другие возрастные изменения кожи тела и лица"),
            ("Акне и расширенные поры", "Акне, повышенная активность сальных желез, черные точки, расширенные поры"),
            ("Купероз и розацеа", "Склонность к куперозу и розацеа"),
            ("Пигментация, растяжки, шрамы", "Пигментные пятна, растяжки и шрамы"),
            ("Новообразования кожи", "Кожные новообразования"),
            ("Коррекция фигуры", "Целлюлит, локальные жировые отложения, второй подбородок")]

DIRS = ["Инъекционная косметология", "Аппаратная косметология", "Коррекция фигуры", "Косметология для мужчин",
        "Лазерная косметология", "Пилинги и уходы за кожей", "Терапевтическая косметология",
        "Удаление образований и дефектов кожи", "Нитевой лифтинг", "Подтяжка декольте"]

EQUIPMENT = [("eq1", False, "Камера кислородная O2one-H810", "Нормобарическая оксигенотерапия: ускоряет восстановление, снижает отёки и улучшает структуру кожи."),
             ("eq2", True, "Аппарат R-SHOCK для ТЕКАР-терапии", "Снимает боль, воспаление и отёки за 3–5 минут. Применяется в реабилитации после процедур и операций."),
             ("eq3", False, "PAL LipoSculptor", "Вибрационная технология моделирования тела с минимальной травматичностью и быстрым восстановлением.")]

# кейсы — те же фото и подписи, что на странице услуги (assets/img/svc)
CASES = [("/assets/img/svc/case1", "Инъекционная косметология · Контурная пластика", None, None),
         ("/assets/img/svc/case2", "Фейслифтинг", B.CASE_TEXT, None)]

FAQ = ["Как часто можно делать инъекционные процедуры?", "Через сколько будет виден результат и сколько он держится?",
       "Есть ли реабилитация и можно ли сразу вернуться к делам?", "Как подобрать процедуру, если не знаешь, что нужно?"]


def problems():
    cards = "".join(f'''<article class="sx-prob">
      <img class="sx-prob__ico" src="{ICO}/ico{i + 1}.svg" alt="" width="64" height="64" loading="lazy">
      <div class="sx-prob__text"><h3 class="h4">{e(t)}</h3><p class="b muted">{e(d)}</p></div>
      <a class="btn btn--secondary sx-more" href="#">Подробнее</a>
    </article>''' for i, (t, d) in enumerate(PROBLEMS))
    return f'''<section class="sec-line sx-sec js-spy js-carousel" id="problemy">{head("Какие проблемы решает косметология", nav="1/1")}
  <div class="track sx-probs js-track">{cards}</div>
</section>'''


def dirs():
    cards = "".join(f'''<article class="sx-kd js-reveal" style="--i:{i % 5}">
      <div class="sx-kd__photo"><img src="{IMG}/dir{i + 1}.webp" alt="" loading="lazy" width="336" height="480"></div>
      <div class="sx-kd__body"><h3 class="h4">{e(t)}</h3><a class="btn btn--secondary sx-more" href="{by_label(t, R["uslugi"])}">Смотреть услуги</a></div>
    </article>''' for i, t in enumerate(DIRS))
    return f'''<section class="sec-line sx-sec js-spy" id="napravleniya">{head("Направления", "Десять направлений косметологии ОН КЛИНИК.")}
  <div class="sx-kds track">{cards}</div>
</section>'''


def video():
    return f'''<section class="sec-line sx-sec sx-video-sec js-spy" id="video">{head("Видео")}
  <div class="wrap"><div class="sx-video">
    <a class="sx-video__media js-reveal js-reveal--fade" href="{R['video']}" aria-label="Смотреть видео: Косметология">
      <span class="sx-video__play"><img src="/assets/icons/blefaroplastika/play.svg" alt="" width="60" height="60"></span>
    </a>
    <div class="sx-video__body">
      <h3 class="h3">Косметология</h3>
      <p class="b">Клиника антивозрастной медицины: гладкая кожа, удаление причин проблем. Всё как в Европе</p>
    </div>
  </div></div>
</section>'''


def equipment():
    cards = "".join(f'''<a class="sx-eq js-reveal" href="{R["apparat"]}" style="--i:{i}">
      <span class="sx-eq__photo"><img class="{"is-fit" if fit else ""}" src="{IMG}/{img}.webp" alt="" loading="lazy" width="580" height="400"></span>
      <span class="sx-eq__body"><span class="h4">{e(t)}</span><span class="bl">{e(d)}</span></span>
    </a>''' for i, (img, fit, t, d) in enumerate(EQUIPMENT))
    lead = "Лазерные и радиоволновые системы последнего поколения, аппараты для реабилитации и восстановления кожи."
    return f'''<section class="sec-line sx-sec js-spy" id="oborudovanie">{head("Оборудование", lead)}
  <div class="sx-eqs track">{cards}</div>
</section>'''


def build():
    content = "\n".join([
        X.hero(SLUG, "kosm", "косметология", "Косметология",
               "Клиника антивозрастной медицины: гладкая кожа, удаление причин проблем. Всё как в Европе",
               "Клиника антивозрастной медицины: гладкая кожа, удаление причин проблем. Всё как в Европе",
               "Записаться к косметологу", "Записаться на бесплатную консультацию", PROMOS, big_w=1536, big_h=1024),
        X.intro(TOC, LEAD, PARAS, "kosm"),
        problems(),
        rule(), dirs(),
        rule(), video(),
        rule(), equipment(),
        X.why(), X.awards_row(),
        X.doctors("Наши косметологи", "kosmetologi"),
        X.cases(CASES),
        B.cta(),
        X.faq(FAQ),
        rule(), X.media(),
        X.reviews(),
        B.addresses(),
        X.island(TOC),
    ])
    html = S.page("Косметология — ОН КЛИНИК", content, css=X.CSS, inner=False, main_class="page--sx page--kosm",
                  desc="Тестовая страница раздела ОН КЛИНИК: косметология.",
                  preload=(f"{IMG}/hero-1440.webp 1440w, {IMG}/hero.webp 1536w", "100vw"))
    return f"{SLUG}.html", html


if __name__ == "__main__":
    X.write(*build())
