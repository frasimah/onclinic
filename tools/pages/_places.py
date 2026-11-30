"""Общие помощники группы «places» (клиники и оборудование). Файл с «_» сборщик пропускает."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build as B  # noqa: E402
import layout as S  # noqa: E402
from build import e, snav  # noqa: E402,F401

CSS = ["css/places.css"]
ROOT = Path(__file__).resolve().parent.parent.parent


def img(slug, name, alt="", w=None, h=None, cls="", lazy=True, mobile=None):
    """<img> (или <picture> с мобильной версией) из /assets/img/<slug>/."""
    size = f' width="{w}" height="{h}"' if w and h else ""
    load = ' loading="lazy"' if lazy else ""
    c = f' class="{cls}"' if cls else ""
    tag = f'<img{c} src="/assets/img/{slug}/{name}" alt="{e(alt)}"{load}{size}>'
    if mobile:
        return f'<picture><source media="(max-width: 767px)" srcset="/assets/img/{slug}/{mobile}">{tag}</picture>'
    return tag


def head(title, nav=None, extra=""):
    """Заголовок секции кита: H2 + (необязательно) стрелки карусели."""
    n = snav(title) if nav else ""
    return f'<div class="sec-head wrap"><h2 class="h2" data-reveal>{title}</h2>{n}{extra}</div>'


def br(text):
    """Перенос строки из макета (\\n) → <br>, остальное экранируется."""
    return "<br>".join(e(t.strip()) for t in text.split("\n"))


def phone(line):
    """«+7 (495) 223-22-22 (многоканальный)» → номер ссылкой tel:, остальное текстом."""
    import re
    m = re.match(r"(\+7 \(\d{3}\) [\d-]+)(.*)", line)
    if not m:
        return e(line)
    num, rest = m.groups()
    digits = re.sub(r"\D", "", num)
    rest = e(rest)
    if "@" in rest:
        mail = rest.split("·")[-1].strip()
        rest = rest.replace(mail, f'<a href="mailto:{mail}">{mail}</a>')
    return f'<a href="tel:+{digits}">{e(num)}</a>{rest}'


def write(slug, html):
    (ROOT / f"{slug}.html").write_text(html, encoding="utf-8")
    print(f"{slug}.html", len(html) // 1024, "KB")
