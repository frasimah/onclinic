"""Общее для группы «Кейсы»: карточка кейса и шторка «до/после». Тексты — дословно из макетов «Кейсы» и «страница кейса»."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from build import ARR, e  # noqa: E402
from routes import R  # noqa: E402

IMG = "/assets/img/keisy"

# кейсы из макета «Кейсы — 1920»: фото, название, врач
CASES = {
    "c1": ("Пластика лица · Ринопластика", "Ким Денис Сонхаевич"),
    "c2": ("Пластика лица · Блефаропластика", "Глебова Юлия Борисовна"),
    "c3": ("Инъекционная косметология · Контурная пластика", "Мельниченко Наталья Николаевна"),
}

# ручка карточки: стеклянный круг со стрелками (как в макете)
KNOB = ('<svg viewBox="0 0 54 54" aria-hidden="true">'
        '<path d="M16.3347 27.825C15.8884 27.3694 15.8884 26.6306 16.3347 26.1751L22.049 20.3417C22.4953 19.8861 23.2189 19.8861 23.6653 20.3417C24.1116 20.7973 24.1116 21.536 23.6653 21.9916L18.7591 27L23.6653 32.0084C24.1116 32.464 24.1116 33.2027 23.6653 33.6583C23.2189 34.1139 22.4953 34.1139 22.049 33.6583L16.3347 27.825Z" fill="#fff"/>'
        '<path d="M37.6653 26.175C38.1116 26.6306 38.1116 27.3694 37.6653 27.8249L31.951 33.6583C31.5047 34.1139 30.7811 34.1139 30.3347 33.6583C29.8884 33.2027 29.8884 32.464 30.3347 32.0084L35.2409 27L30.3347 21.9916C29.8884 21.536 29.8884 20.7973 30.3347 20.3417C30.7811 19.8861 31.5047 19.8861 31.951 20.3417L37.6653 26.175Z" fill="#fff"/></svg>')
# ручка шторки на странице кейса: белая «таблетка» со стрелками
PILL = ('<svg viewBox="0 0 38 64" aria-hidden="true"><path d="M14 26l-6 6 6 6M24 26l6 6-6 6" fill="none" stroke="#101010" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg>')

CMP_ATTRS = ('tabindex="0" role="slider" aria-label="Сравнение: до и после" '
             'aria-valuemin="0" aria-valuemax="100" aria-valuenow="50"')


def card(key, i=0, more=True, extra="", reveal=True):
    """Карточка кейса: шторка «до/после», название, врач, «Подробнее»."""
    title, doc = CASES[key]
    first, last = doc.rsplit(" ", 1)
    btn = f'<a class="btn btn--secondary kcard__more" href="{R["keis"]}">Подробнее</a>' if more else ""
    rev_cls = "js-reveal" if reveal else ""
    cls = " ".join(x for x in ("kcard", extra, rev_cls) if x)
    rev_style = f' style="--i:{i % 3}"' if reveal else ""
    return f'''<article class="{cls}"{rev_style}>
      <div class="cmp js-compare" {CMP_ATTRS}>
        <img src="{IMG}/{key}-after.webp" alt="После" loading="lazy" width="580" height="473">
        <img class="cmp__before" src="{IMG}/{key}-before.webp" alt="До" loading="lazy" width="580" height="473">
        <span class="cmp__knob">{KNOB}</span>
      </div>
      <div class="kcard__body">
        <h3 class="h4 kcard__title"><a href="{R["keis"]}">{e(title)}</a></h3>
        <p class="b kcard__doc"><span>Врач:</span> <a href="{R["vrach"]}">{e(first)} <span class="nobr">{e(last)}{ARR}</span></a></p>
        {btn}
      </div>
    </article>'''


def compare(before, after, w, h, note=None, eager=False):
    """Шторка «до/после» страницы кейса: метки «До»/«После», белая ручка, стеклянная плашка с подписью."""
    load = "" if eager else ' loading="lazy"'
    note_html = f'<span class="kcmp__note">{e(note)}</span>' if note else ""
    return f'''<div class="cmp kcmp js-compare" {CMP_ATTRS}>
        <img src="{after}" alt="После"{load} width="{w}" height="{h}">
        <img class="cmp__before" src="{before}" alt="До"{load} width="{w}" height="{h}">
        <span class="cmp__line"></span><span class="cmp__knob">{PILL}</span>
        <span class="kcmp__tag kcmp__tag--b">До</span><span class="kcmp__tag kcmp__tag--a">После</span>
        {note_html}
      </div>'''
