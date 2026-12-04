#!/usr/bin/env python3
"""Новость — детальная: макет «Новость — детальная — 1920» (3781:10824) и «— 390 (mobile)» (3887:11724)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _extra as X  # noqa: E402
from _extra import R, S, e  # noqa: E402

SLUG = "novost-detalnaya"

LABEL = "НОВОСТЬ  ·  14 ИЮЛЯ 2026"
TITLE = "Результат ментопластики пластического хирурга, кмн Сорвина Владимира Андреевича"
PARAS = [
    "Более половины всех мужчин мечтают о мужественном, волевом подбородке и более брутальных чертах лица. Сегодня им может помочь операция ментопластика (гениопластика подбородка). Это сложная операция, требующая высокой квалификации хирурга (пластического, челюстно-лицевого) и тщательной подготовки.",
    "Пластика подбородка проводится с использованием имплантов или без, чтобы скорректировать врожденные или приобретенные недостатки подбородочной области, придать подбородку и лицу в целом другую форму, симметричность. На сегодняшний день операция становится все более популярной как у женщин, так и мужчин, мечтающих обрести четкий овал. Но чаще ее все-таки делают мужчины, мечтающие сделать лицо более мужественным (по данным Американского общества пластических хирургов за 2019 год, 57% всех ментопластик выполнялись у мужчин).",
    "Пациент Р. обратился в ОН КЛИНИК с проблемой сглаженного, недостаточно выделяющегося подбородка. Сегодня делимся с вами его фото-результатами после гениопластики у пластического хирурга, КМН Сорвина Владимира Андреевича.",
]

RELATED = [
    ("n4", "Новый взгляд: маленькая операция, которая омолаживает все лицо",
     "Делимся с вами историями пациенток с фото до и после операций по пластике век нашего пластического хирурга Олега Алексеевича Бережинского.", "14.07.2026"),
    ("n2", "4 шага к идеальному весу: какие специалисты могут помочь?",
     "Эффективное и устойчивое снижение веса требует не только физических изменений, но и комплексного подхода, включающего медицинскую, диетологическую и психологическую поддержку, а также, при необходимости, эстетическую коррекцию. Подробнее в статье.", "14.07.2026"),
    ("n5", "Прощайте круги под глазами – выбирайте открытый молодой взгляд!",
     "Круги, мешки, синяки под глазами, уставший взгляд и возраст. Хотите забыть обо всем этом в срок от 1 дня? Всего одна небольшая операция преобразит не только ваш взгляд, но и лицо в целом.", "14.07.2026"),
]


def build():
    head = f'''<section class="ex-news-hero wrap">
  {S.crumbs([("новости", R["novosti"]), ("результат ментопластики", None)])}
  <p class="ex-label">{e(LABEL)}</p>
  <h1 class="h1 js-reveal">{e(TITLE)}</h1>
</section>'''

    cover = '''<figure class="wrap ex-news-cover js-reveal js-reveal--fade">
  <img src="/assets/img/novosti/n1.webp" alt="Результат ментопластики пластического хирурга Сорвина В.А." width="1180" height="664" fetchpriority="high">
</figure>'''

    body_paras = "".join(f'<p class="bl">{e(p)}</p>' for p in PARAS)
    article = f'''<article class="wrap ex-news-body js-reveal">
  {body_paras}
</article>'''

    rel_cards = "".join(f'''<article class="ex-blog-card js-reveal" style="--i:{i}">
      <a class="ex-blog-card__photo" href="{R["novost_detail"]}" tabindex="-1" aria-hidden="true">
        <img src="/assets/img/novosti/{img}.webp" alt="" loading="lazy" width="580" height="326">
      </a>
      <h3 class="h4 ex-blog-card__title"><a href="{R["novost_detail"]}">{e(title)}</a></h3>
      <p class="b ex-blog-card__desc">{e(lead)}</p>
      <p class="b muted">{e(date)}</p>
      <a class="btn btn--micro" href="{R["novost_detail"]}">Читать</a>
    </article>''' for i, (img, title, lead, date) in enumerate(RELATED))

    related_sec = f'''<section class="ex-sec sec-line wrap">
  <div class="ex-shead"><h2 class="h2 js-reveal">Другие новости</h2></div>
  <div class="ex-blog-grid">{rel_cards}</div>
</section>'''

    content = "\n".join([head, cover, article, related_sec])
    return f"{SLUG}.html", S.page(
        f"{TITLE} — ОН КЛИНИК",
        content,
        css=X.CSS,
        js=X.JS,
        main_class="ex ex--novost-detail",
        desc=PARAS[0],
    )


if __name__ == "__main__":
    X.save(build)
