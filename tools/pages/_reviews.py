"""Группа «Отзывы»: общие данные и разметка страниц «Отзывы» и «Видеоотзывы», окно «Оставить отзыв».
Тексты — дословно из макетов «Отзывы», «Видеоотзывы», «Оставить отзыв» (1920 / 390). Сборщик файлы с «_» пропускает."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build as B  # noqa: E402
import layout as S  # noqa: E402
from routes import R  # noqa: E402

e, ARR, NB = B.e, B.ARR, B.NB
IMG = "/assets/img/video-otzyvy"

DIR_CHIPS = [
    ("all", "Все направления"),
    ("plastic", "Пластическая хирургия"),
    ("cosmetology", "Косметология"),
    ("trichology", "Трихология"),
    ("podology", "Медицинский маникюр и педикюр"),
]

MAISKY, EREMENKO = "Майский Иван Алексеевич", "Еременко Валерий Сергеевич"
_R = [
    ("Елена З.", "Делала блефаропластику, врач посоветовал микротоки для снятия отеков. Честно, не ожидала такого эффекта! Синяки ушли за неделю, вместо двух, как обещали. Очень довольна сервисом в ОН КЛИНИК.",
     "25 сентября 2023", MAISKY, "plastic"),
    ("Екатерина В.", "После абдоминопластики переживала, что долго будут отеки и шов заживет грубо. Хирург посоветовала курс TECAR-терапии. Начала на 5-й день. Уже после третьей процедуры отек спал настолько, что смогла надеть обычную одежду. Шов заживал ровно, рубец сейчас тонкий и светлый. Очень довольна, что добавила этот метод в реабилитацию!",
     "09 апреля 2026", EREMENKO, "plastic"),
    ("Анна Е.", "Я очень боялась отеков после ринопластики, так как у меня ответственная работа и не было возможности сидеть дома месяц. Хирург в ОН КЛИНИК посоветовал курс кислородной камеры. Эффект превзошел ожидания! Уже на 4-й день после операции я могла выйти в люди с легким тональным кремом – синяки под глазами практически исчезли, а основной отек спал через неделю. Очень довольна, что не пожалела времени на реабилитацию.",
     "25 сентября 2023", MAISKY, "plastic"),
    ("Светлана М.", "Беспокоил купероз и тусклый цвет лица. После курса лицо засияло, краснота ушла. Аппарат современный, специалисты вежливые. Теперь буду ходить на поддерживающие сеансы только в ОН КЛИНИК.",
     "09 апреля 2026", EREMENKO, "cosmetology"),
]
REVIEWS = _R * 2  # в макете восемь карточек: четыре отзыва дважды

# img, позиция кадра на телефоне (лицо в центре кадра), имя, текст, дата, врач, направление
_SERGEY = ("sergey", "60%", "Сергей", "Как я вернул прекрасное зрение после шестидесяти лет! Мой благодарный видеоотзыв об успешном поэтапном лечении катаракты и отслоения сетчатки благодаря настоящему профессионализму и золотым рукам врача Селивановой Людмилы Юрьевны.",
           "25 сентября 2023", EREMENKO, "plastic")
_ANNA = ("anna", "50%", "Анна Е.", "Пациентка делится историей лечения врожденной дисплазии бедра после двух лет постоянной боли и благодарит доктора Самойлова за скорую операцию, а менеджера Викторию — за чуткое сопровождение.",
         "25 сентября 2023", EREMENKO, "cosmetology")
VIDEOS = [_SERGEY, _ANNA, _ANNA, _SERGEY, _SERGEY, _ANNA]

PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M24 12 0 0v24z" fill="#fff"/></svg>'
CROSS = '<svg viewBox="0 0 31 31" aria-hidden="true"><path d="M.5.5l30 30M.5 30.5l30-30" fill="none" stroke="currentColor" stroke-linecap="round"/></svg>'
SEL_CHEV = '<svg class="rfield__chev" viewBox="0 0 16 9" aria-hidden="true"><path d="M.36.36 8 8 15.64.36" fill="none" stroke="currentColor" stroke-width="1.02"/></svg>'


def _doc(name):
    return f'<p class="b rv-doc"><span>Врач:</span><a class="rv-link" href="{R["vrach"]}">{e(name)}{ARR}</a></p>'


def _body(name, text, date):
    return f'''<div class="rv-body">
        <h2 class="h3">{e(name)}</h2>
        <p class="b">{e(text)}</p>
        <p class="b rv-date">{e(date)}</p>
      </div>'''


def dir_filter():
    """Фильтр по направлениям (5 чипов без метки «Направление», макеты «Отзывы» и «Видеоотзывы»)."""
    btns = "".join(
        f'<button class="rv-chip{" is-on" if i == 0 else ""} js-rv-dir" type="button" data-dir="{key}" aria-pressed="{"true" if i == 0 else "false"}">{e(label)}</button>'
        for i, (key, label) in enumerate(DIR_CHIPS)
    )
    return f'<div class="rv__dirs" role="group" aria-label="Фильтр по направлению"><div class="rv-chips">{btns}</div></div>'


def toolbar(video):
    """«Только с видео» (переход между отзывами и видеоотзывами) и кнопка окна «Оставить отзыв»."""
    href, on = (R["otzyvy"], " is-on") if video else (R["video"], "")
    return f'''<div class="rv__bar">
    <a class="rv-switch{on} js-rswitch" href="{href}" role="switch" aria-checked="{"true" if video else "false"}"><span class="rv-switch__track"></span><span>Только с{NB}видео</span></a>
    <button class="btn btn--primary rv__add js-rmodal-open" type="button" aria-haspopup="dialog" aria-controls="rmodal">Оставить отзыв</button>
  </div>'''


def reviews_grid():
    return "".join(f'''<article class="rv-item rv-card js-reveal" style="--i:{i % 2}" data-dir="{dkey}">
      {_body(n, t, d)}
      {_doc(doc)}
    </article>''' for i, (n, t, d, doc, dkey) in enumerate(REVIEWS))


def videos_grid():
    return "".join(f'''<article class="rv-item vrev js-reveal" style="--i:{i % 2}" data-dir="{dkey}">
      <div class="vrev__media" style="--mx:{mx}">
        <img src="{IMG}/{img}.webp" alt="{e(n)} — видеоотзыв" loading="{"eager" if i < 2 else "lazy"}" width="1536" height="{822 if img == "sergey" else 875}">
        <button class="vrev__play" type="button" aria-label="Смотреть видеоотзыв: {e(n)}">{PLAY}</button>
      </div>
      <div class="vrev__body">
        {_body(n, t, d)}
        {_doc(doc)}
      </div>
    </article>''' for i, (img, mx, n, t, d, doc, dkey) in enumerate(VIDEOS))


def modal():
    docs = "".join(f'<option>{e(d[0])}</option>' for d in B.DOCS)
    return f'''<div class="rmodal js-rmodal" id="rmodal" aria-hidden="true">
  <div class="rmodal__shade js-rmodal-close"></div>
  <div class="rmodal__box" role="dialog" aria-modal="true" aria-labelledby="rmodal-title" tabindex="-1">
    <button class="rmodal__close js-rmodal-close" type="button" aria-label="Закрыть">{CROSS}</button>
    <h2 class="h2" id="rmodal-title">Оставить отзыв</h2>
    <form class="rmodal__form js-rform" novalidate>
      <div class="rmodal__fields">
        <label class="rfield"><input name="name" type="text" placeholder="Ваше имя" autocomplete="name" aria-label="Ваше имя"></label>
        <label class="rfield rfield--select"><select name="doctor" aria-label="Врач"><option value="" selected>Врач</option>{docs}</select>{SEL_CHEV}</label>
        <label class="rfield rfield--area"><textarea name="text" placeholder="Текст отзыва: *" required aria-label="Текст отзыва"></textarea></label>
      </div>
      <label class="consent-check rmodal__consent">
        <input class="js-consent" type="checkbox" name="consent" required>
        <span>Я даю согласие на{NB}<a href="{R["pacientam"]}">обработку персональных данных</a></span>
      </label>
      <button class="btn btn--secondary rmodal__send" type="submit">Отправить</button>
      <div class="form-note-wrap" aria-live="polite">
        <p class="b form-note form-note--ok js-form-ok" hidden>Спасибо! Ваш отзыв отправлен на модерацию.</p>
        <p class="b form-note form-note--err js-form-err" hidden>Напишите текст отзыва и подтвердите согласие на обработку персональных данных.</p>
      </div>
    </form>
  </div>
</div>'''


def page(video):
    grid = videos_grid() if video else reviews_grid()
    content = "\n".join([
        S.phead("Отзывы", [("отзывы", None)]),
        f'''<section class="rv wrap{" rv--video" if video else ""}" aria-label="{"Видеоотзывы" if video else "Отзывы пациентов"}">
  {dir_filter()}
  {toolbar(video)}
  <div class="rv__grid">{grid}</div>
  <p class="b rv__empty js-rv-empty" hidden>По выбранному направлению отзывов пока нет. Вы можете <button class="rv__empty-btn js-rmodal-open" type="button">оставить отзыв</button> или выбрать другое направление.</p>
  <div class="rv__more"><button class="btn btn--secondary" type="button">Показать ещё</button></div>
</section>''',
        B.cta(),
        B.addresses(),
        modal(),
    ])
    title = "Видеоотзывы — ОН КЛИНИК" if video else "Отзывы — ОН КЛИНИК"
    return S.page(title, content, css=["css/reviews.css"], js=["js/reviews.js"], main_class="rv-page")
