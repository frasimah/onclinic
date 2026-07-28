# ОН КЛИНИК — сайт

Статические страницы клиники ОН КЛИНИК, собранные на общей дизайн-системе
(токены + компоненты). Без сборки и без внешних зависимостей — открываются
напрямую в браузере.

## Страницы
- **`index.html`** — лендинг «Блефаропластика».
- **`ultraformer.html`** — «SMAS-лифтинг на аппарате Ultraformer III». Контент 1:1
  из источника onclinic; hero-типографика Tenor Sans как в Figma; оригинальные
  фото аппарата и доктора.

## Структура
- `styles.css` — точка входа (импортирует токены и компоненты).
- `tokens/` — цвета, типографика, spacing, `@font-face` (шрифты self-hosted в `assets/fonts/`).
- `css/` — `components.css` (UI-компоненты), `page.css` (лендинг), `ultraformer.css` (страница Ultraformer).
- `assets/images/` — фотографии; `assets/fonts/` — шрифты (.ttf).
- `app.js` — интерактив лендинга (табы, аккордеон, слайдер «до/после»).
- `IMPLEMENTATION.md` — как всё собрано, источники, оговорки.

## Запуск
```
python3 -m http.server 8080
# → http://localhost:8080/  и  http://localhost:8080/ultraformer.html
```
