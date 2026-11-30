"""Общие части группы «news» (СМИ о нас, Новости, Акции, Акция/Новость — детальная). Сборщик файлы с «_» пропускает."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build as B  # noqa: E402
from build import e  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
CSS = ["css/news.css"]


def save(build):
    name, html = build()
    (ROOT / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")


def snav(label):
    """Стрелки карусели — только на телефоне (на десктопе карточки стоят сеткой)."""
    return f'<div class="nw-snav">{B.snav(label)}</div>'


def paras(text):
    """Текст макета с пустыми строками → абзацы."""
    return "".join(f"<p>{e(p)}</p>" for p in text.split("\n\n"))


def news_card(i, img, w, h, title, lead, meta, href, logo=None, extra_cls=""):
    """Карточка новости / публикации (компонент «Карточка / Новость»)."""
    logo_html = ""
    if logo:
        src, alt, lw = logo
        logo_html = f'<div class="nw-card__logo"><img src="/assets/icons/smi/{src}.svg" alt="{e(alt)}" style="--w:{lw}" loading="lazy"></div>'
    lead_html = "<br>".join(e(x) for x in lead.replace("\r\n", "\n").split("\n"))
    meta_html = "".join(f"<span>{e(m)}</span>" for m in meta)
    cls = f"nw-card {extra_cls}".strip()
    return f'''<article class="{cls}" data-reveal style="--i:{i % 3}">
      <a class="nw-card__photo" href="{href}" tabindex="-1" aria-hidden="true"><img src="{img}" alt="" loading="lazy" width="{w}" height="{h}"></a>
      {logo_html}<div class="nw-card__text">
        <h2 class="h4"><a href="{href}">{e(title)}</a></h2>
        <p class="b nw-card__lead">{lead_html}</p>
        <p class="b nw-card__meta">{meta_html}</p>
      </div>
      <a class="btn btn--secondary nw-card__btn" href="{href}">Читать</a>
    </article>'''


def rich(parts):
    """[("текст", False), ("260 000 ₽", True)] → текст с красными фрагментами."""
    return "".join(f'<span class="nw-red">{e(t)}</span>' if red else e(t) for t, red in parts)
