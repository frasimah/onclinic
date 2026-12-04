# ОН КЛИНИК — тестовый сайт

Статическая вёрстка страниц по макетам Figma `WMlLVMRQKqWmjZvlLfEEmG` (страница «Ready concept»: десктоп 1920 и
телефон 390), с анимациями и внутренними ссылками. Без сборщика и зависимостей.

- `tools/routes.py` — карта страниц (ключ → чистый адрес); все внутренние ссылки берутся отсюда.
- `tools/layout.py` — обёртка документа (`S.page`, `S.doc`), шапка внутренней страницы (`S.phead`), крошки, плашка cookie.
- `tools/build.py` — Главная (`index.html`) и общие блоки: шапка с меню «Услуги» и выпадающими пунктами, мобильное меню,
  подвал, врачи, кейсы, отзывы, форма записи, адреса…
- `tools/build_service.py` — страница услуги «Биоревитализация», стили `service.css`.
- `tools/pages/*.py` — остальные страницы (у каждой `build()`), стили групп — `css/*.css`, поведение — `js/*.js`.
- `styles.css` — токены кита, общие блоки, брейкпоинты 1365 / 1199 / 1023 / 767; `app.js` — общее поведение.
- `assets/img` — WebP из макетов; `assets/raw` — исходники выгрузки (на Vercel не уходят).

Собрать всё: `python3 tools/build_all.py`. Локально: `python3 tools/serve.py 8090` (чистые адреса и 404, как на Vercel).
Проверка: `node tools/shoot.js <папка> http://localhost:8090/<адрес>` — снимки и поиск переполнения/ошибок.
Выкладка: `vercel deploy --prod` (проект `kataagency/onclinic-home`, https://onclinic-home.vercel.app).
Репозитории:
- Исходный сайт и генератор: https://github.com/frasimah/onclinic
- Статический экспорт (GitHub Pages): https://github.com/frasimah/onclinic-site → https://frasimah.github.io/onclinic-site/

Новые разделы:
- `/vakansii` (`vakansii.html`) — Вакансии
- `/vakansiya` (`vakansiya.html`) — Вакансия — детальная
- `/novost-detalnaya` (`novost-detalnaya.html`) — Новость — детальная
- `/sredstva-po-uhodu` (`sredstva-po-uhodu.html`) — Средства по уходу
- `/problemy-i-resheniya` (`problemy-i-resheniya.html`) — Проблемы и решения
- `/problema` (`problema.html`) — Проблема и решение — детальная
- `/beauty-blog` (`beauty-blog.html`) — Beauty Блог

Страницы закрыты от индексации (`noindex`). Инструкция для исполнителей — `tools/AGENTS.md`.
