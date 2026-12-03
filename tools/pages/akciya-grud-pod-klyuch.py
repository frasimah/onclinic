#!/usr/bin/env python3
"""Лендинг «Акция „Грудь под ключ“». Макет «ЛЕНДИНГ · Акция «Грудь под ключ» — 1920» (3565:9408) / «— 390 (mobile)» (3567:26921).
Шапка и подвал в макете — общие (как на Главной). Собрать: python3 tools/pages/akciya-grud-pod-klyuch.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import layout as S  # noqa: E402
from build import NB, e  # noqa: E402
from routes import R  # noqa: E402

SLUG = "akciya-grud-pod-klyuch"
IMG = f"/assets/img/{SLUG}"

TRUST = [("4.8", "рейтинг клиники на 2ГИС"), ("97%", "пациентов рекомендуют клинику"),
         ("18", "пластических хирургов, к.м.н."), ("0%", "рассрочка до 12 месяцев")]
PACKAGE = [("Импланты премиум-класса", "Анатомические или круглые, подбираются по вашей анатомии на консультации"),
           ("Операция и наркоз", "В собственной операционной клиники, работа хирурга и анестезиолога"),
           ("Обследование перед операцией", "Анализы крови, коагулограмма, ЭКГ, флюорография, приёмы терапевта"),
           ("Сутки в стационаре", "Палата с наблюдением врача и медсестры, питание, круглосуточный пост"),
           ("Компрессионное бельё", "Выдаётся в клинике сразу после операции, размер подбирается заранее"),
           ("Все контрольные осмотры", "Перевязки, снятие швов и наблюдение до полного восстановления")]
STEPS = [("1 ЭТАП", "Консультация", "Осмотр, подбор импланта и 3D-моделирование результата. Бесплатно"),
         ("2 ЭТАП", "Обследование", "Анализы крови, коагулограмма, ЭКГ и флюорография — входят в пакет"),
         ("3 ЭТАП", "Операция", "Под общим наркозом в собственной операционной, длительность 1,5–2,5 часа"),
         ("4 ЭТАП", "Стационар", "Сутки под наблюдением врача и медсестры, круглосуточный пост"),
         ("5 ЭТАП", "Осмотры", "Перевязки по графику, снятие швов на 7–10-й день"),
         ("6 ЭТАП", "Результат", "Форма стабилизируется в течение 3–6 месяцев")]
DOCTORS = [("doc1", "Еременко Валерий Сергеевич", "Стаж 25 лет"),
           ("doc2", "Глебова Юлия Борисовна", "Стаж 26 лет"),
           ("doc3", "Майский Иван Алексеевич", "Стаж 22 года")]
REHAB = [("Первые сутки", "Вы остаётесь в стационаре. Обезболивание, контроль состояния, первая перевязка утром."),
         ("Первая неделя", "Компрессионное бельё круглосуточно. Перевязки в клинике по графику, снятие швов на 7–10-й день."),
         ("Первый месяц", "Ограничение нагрузок и сна на животе. Контрольный осмотр через 2 и 4 недели."),
         ("3–6 месяцев", "Форма стабилизируется окончательно. Финальный осмотр и фотопротокол результата.")]
RESULTS = ["Обращалась с целью проведения риносептопластики. Была сильная асимметрия, искривлена носовая перегородка. "
           "Я довольна результатом: носик получился аккуратный, эстетичный и очень естественный.",
           "Пришла на консультацию. Доктор очень понравился: говорит по делу, на все вопросы отвечал быстро и доступно. "
           "Уже через 5 минут я знала, что он мой врач.",
           "Делала курс из четырёх процедур. Кожа стала плотнее, ушла тусклость, макияж ложится ровнее. "
           "Результат виден не сразу, но к концу курса разница очевидная."]
TERMS = [("Срок", "с 1 по 31 августа 2026 года"), ("Клиники", "Таганская, Новый Арбат"),
         ("Цена по акции", f"260{NB}000{NB}₽ вместо 380{NB}000{NB}₽"), ("Что нужно", "сообщить об акции при записи"),
         ("Рассрочка", "до 12 месяцев без переплаты, оформление в клинике")]
FAQ = ["Как подбирают размер и форму импланта?", "Сколько длится восстановление и когда можно на работу?",
       "Можно ли кормить грудью после маммопластики?", "Нужно ли менять импланты через несколько лет?",
       "Что входит в цену, а за что придётся доплатить?", "Можно ли оформить рассрочку и как это работает?"]
FORM_STEPS = [("ШАГ 1", "Перезвоним", "В течение 15 минут в рабочее время, с 8:00 до 23:00"),
              ("ШАГ 2", "Подберём время", "Врача и клинику — Таганская или Новый Арбат"),
              ("ШАГ 3", "Придёте на приём", "Консультация бесплатная, цена по акции фиксируется")]


def head(title, sub=None, sub_cls=""):
    s = f'<p class="lsub{sub_cls}">{e(sub)}</p>' if sub else ""
    return f'<div class="lhead"><h2 class="lh2 js-reveal">{e(title)}</h2>{s}</div>'


def hero():
    return f'''<div class="wrap lcrumbs">{S.crumbs([("акции", R["akcii"]), ("грудь «под ключ»", None)])}</div>
<section class="lhero wrap">
  <div class="lhero__text">
    <span class="lbadge lbadge--dark">ТОЛЬКО С 1 ПО 31 АВГУСТА 2026</span>
    <h1 class="lhero__title js-reveal">Грудь вашей мечты<br>«под ключ»</h1>
    <p class="lhero__lead">Увеличение груди с имплантами премиум-класса. Операция, наркоз, стационар и всё ведение — одной суммой, без доплат в процессе.</p>
    <div class="lprice"><span class="lprice__new">260{NB}000{NB}₽</span><s class="lprice__old">380{NB}000{NB}₽</s><span class="lbadge">ВЫГОДА 120{NB}000{NB}₽</span></div>
    <div class="lfree"><p class="lfree__title">Бесплатно до операции</p><p class="lfree__text">Консультация пластического хирурга · 3D-моделирование результата · разбор анализов</p></div>
    <a class="btn btn--primary lhero__btn" href="#zapis">ЗАПИСАТЬСЯ НА КОНСУЛЬТАЦИЮ</a>
    <p class="lnote">Консультация бесплатная и ни к чему не обязывает</p>
  </div>
  <div class="lhero__photo"><img src="{IMG}/hero.webp" alt="" width="848" height="1264" fetchpriority="high"></div>
</section>'''


def trust():
    items = "".join(f'<li class="ltrust__item js-reveal" style="--i:{i}"><span class="ltrust__num">{e(n)}</span><span class="lt">{e(t)}</span></li>'
                    for i, (n, t) in enumerate(TRUST))
    return f'<ul class="ltrust wrap">{items}</ul>'


def package():
    items = "".join(f'<li class="lpack__item"><h3 class="h4">{e(t)}</h3><p class="lt">{e(d)}</p></li>' for t, d in PACKAGE)
    return f'''<section class="lsec">
  <div class="wrap">{head("Что входит в пакет", "Всё, что нужно для операции и восстановления, уже посчитано. Доплат в процессе нет.")}</div>
  <ul class="lpack lstrip track">{items}</ul>
</section>'''


def steps():
    items = "".join(f'<li class="lstep js-reveal" style="--i:{i % 6}"><span class="lstep__n">{e(n)}</span><h3 class="h4">{e(t)}</h3><p class="lt">{e(d)}</p></li>'
                    for i, (n, t, d) in enumerate(STEPS))
    return f'''<section class="lsec">
  <div class="wrap">{head("Как проходит", "От первого звонка до окончательного результата — шесть шагов.")}</div>
  <ol class="lsteps wrap">{items}</ol>
</section>'''


def doctors():
    items = "".join(f'''<li><a class="ldoc" href="{R["vrach"]}">
      <span class="ldoc__photo"><img src="{IMG}/{img}.webp" alt="{e(n)}" loading="lazy" width="843" height="1264"></span>
      <span class="ldoc__text"><span class="h4 ldoc__name">{e(n)}</span><span class="lt">Пластический хирург, к.м.н.</span><span class="lt">{e(x)}</span></span>
    </a></li>''' for img, n, x in DOCTORS)
    return f'''<section class="lsec">
  <div class="wrap">{head("Оперируют пластические хирурги ОН КЛИНИК", "Все — кандидаты медицинских наук с собственной практикой маммопластики.")}</div>
  <ul class="ldocs lstrip track">{items}</ul>
</section>'''


def rehab():
    items = "".join(f'<li class="lrehab__item"><h3 class="h4">{e(t)}</h3><p class="lt">{e(d)}</p></li>' for t, d in REHAB)
    return f'''<section class="lsec">
  <div class="wrap">{head("Восстановление под наблюдением")}</div>
  <div class="lrehab wrap">
    <ul class="lrehab__list">{items}</ul>
    <div class="lrehab__photo"><img src="{IMG}/rehab.webp" alt="" loading="lazy" width="843" height="1264"></div>
  </div>
</section>'''


def results():
    # фото «до/после» в макете — заглушки «реальное фото пациента — от заказчика»: оставлены серыми плашками
    items = "".join(f'''<li class="lres">
      <div class="lres__pair"><div class="lres__col"><span class="lres__ph"></span><span class="lres__tag">ДО</span></div><div class="lres__col"><span class="lres__ph"></span><span class="lres__tag">ПОСЛЕ</span></div></div>
      <div class="lres__text"><p class="lt">{e(t)}</p><p class="lres__name">Имя пациентки · дата операции</p></div>
    </li>''' for t in RESULTS)
    return f'''<section class="lsec">
  <div class="wrap">{head("Результаты пациенток", "Фотографии публикуются с письменного согласия пациента, без ретуши и без изменения ракурса между кадрами.", " lsub--sm")}</div>
  <ul class="lresults lstrip track">{items}</ul>
</section>'''


def terms():
    rows = "".join(f'<div class="lterm"><dt class="lt">{e(k)}</dt><dd>{v}</dd></div>' for k, v in TERMS)
    return f'''<section class="lsec">
  <div class="wrap">{head("Условия акции")}</div>
  <div class="wrap"><dl class="lterms">{rows}</dl><p class="lterms__note">Имеются противопоказания. Необходима консультация специалиста.</p></div>
</section>'''


def faq():
    items = "".join(f'<li class="lfaq__q"><span>{e(q)}</span><span class="lfaq__plus" aria-hidden="true">+</span></li>' for q in FAQ)
    return f'''<section class="lsec">
  <div class="wrap">{head("Частые вопросы")}</div>
  <div class="wrap"><ul class="lfaq">{items}</ul></div>
</section>'''


def form():
    st = "".join(f'<li class="lform__step"><span class="lstep__n">{e(n)}</span><h3 class="h4">{e(t)}</h3><p class="lt">{e(d)}</p></li>'
                 for n, t, d in FORM_STEPS)
    return f'''<section class="lform-sec wrap" id="zapis">
  <form class="lform js-lform" novalidate>
    <h2 class="lform__title js-reveal">Записаться на акцию</h2>
    <p class="lform__sub">Оставьте контакты — администратор перезвонит в течение 15 минут в рабочее время, уточнит удобную дату и запишет к хирургу.</p>
    <ol class="lform__steps">{st}</ol>
    <div class="lform__fields">
      <label class="field"><input name="name" type="text" placeholder="Ваше имя" autocomplete="name"></label>
      <label class="field"><input class="js-lphone" name="phone" type="tel" placeholder="+7 (999) 123-45-67" autocomplete="tel" inputmode="tel" required></label>
      <label class="field"><input name="time" type="text" placeholder="Удобное время для звонка"></label>
    </div>
    <div class="lform__submit">
      <label class="consent-check">
        <input class="js-consent" type="checkbox" name="consent" required>
        <span>Я даю согласие на{NB}<a href="/pacientam">обработку персональных данных</a></span>
      </label>
      <button class="btn btn--primary" type="submit">ЗАПИСАТЬСЯ</button>
    </div>
    <div class="form-note-wrap" aria-live="polite">
      <p class="b form-note form-note--ok js-form-ok" hidden>Заявка отправлена! Администратор свяжется с вами в ближайшее время.</p>
      <p class="b form-note form-note--err js-form-err" hidden>Проверьте номер телефона и подтвердите согласие на обработку персональных данных.</p>
    </div>
  </form>
</section>'''


def build():
    content = "\n".join([hero(), trust(), package(), steps(), doctors(), rehab(), results(), terms(), faq(), form()])
    return f"{SLUG}.html", S.page("Грудь «под ключ» — акция — ОН КЛИНИК", content, css=["css/lending.css"], js=["js/cases.js"],
                                  main_class="page--lend", desc="Акция «Грудь под ключ»: увеличение груди одной суммой, без доплат.",
                                  preload=f"{IMG}/hero.webp")


if __name__ == "__main__":
    name, html = build()
    (Path(__file__).resolve().parent.parent.parent / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
