# ОН КЛИНИК — Блефаропластика landing (static build)

A self-contained, **plain HTML/CSS/JS** implementation of the blepharoplasty
procedure landing page from the design export under `project/`. No build step,
no framework, no runtime transpilation — open `index.html` directly.

## Run

```
# any static server, e.g.
python3 -m http.server 8080
# then open http://localhost:8080/
```

Or just open `index.html` in a browser (fonts load from Google Fonts over the
network; everything else is local).

## Layout

| File | Purpose |
|------|---------|
| `index.html` | The full page, section by section (Hero → Footer), as static markup. |
| `styles.css` | Global entry — a manifest of `@import`s only. |
| `tokens/` | `fonts.css`, `colors.css`, `typography.css`, `spacing.css` — copied verbatim from the export. |
| `css/components.css` | The export's React components ported 1:1 to CSS classes (`.oc-btn`, `.oc-card`, `.oc-doctor`, …). Exact values, no grid-snapping. |
| `css/page.css` | Page + section layout (the `Col`/section wrappers from `sections.jsx`). |
| `app.js` | The three interactions: method tabs, FAQ accordion, before/after slider. |
| `assets/images/` | Clinic photography copied from the export. |

The original design export is preserved untouched under `project/` for reference.

## Fidelity notes

- **Values are transcribed, not rounded.** Paddings, radii (the 2px "soft-square"
  corner, 60px button pills), font sizes, line-heights and the `0.5px` doubled
  hairline borders all match the export exactly.
- **Interactions** mirror `sections.jsx`: the "По методикам" tabs swap the image,
  copy and advantage list (default tab: *Трансконъюктивальная*); FAQ rows expand/
  collapse with a plus→minus glyph; the "Примеры работ" result image wipes with a
  draggable range handle.

## Substitutions & caveats (from the export, carried forward)

- **`doctor-2.png` is a placeholder.** The export's `sections.jsx` references
  `doctor-2.png` (Dr. Майский, in Results + Reviews) but that file was **not present**
  in the exported assets. `assets/images/doctor-2.png` is currently a **copy of
  `doctor-1.png`** so references resolve. **Please supply the real portrait.**
- **Fonts.** The design uses two commercial TypeType faces (**TT Drugs**,
  **TT Travels**) substituted with **Manrope**, and **Tenor Sans** (Latin-only on
  Google Fonts, so Cyrillic headings fall back to a system serif). The token stacks
  keep the originals first — upload licensed files to render them exactly. This is
  unchanged from the export's `readme.md`.
- **No ОН КЛИНИК logo file** exists in the source, so the brand renders as a
  typographic wordmark in the nav and footer (per the export's policy).

## Scope

Per the implementation brief, this covers the **landing page only** — the single
deliverable the source `.fig` defines. The 22 reusable components exist in the
export as React primitives; here they live as the CSS classes that compose this
one page rather than as a standalone library.

---

# Second page — `ultraformer.html` (SMAS-лифтинг на аппарате Ultraformer III)

The equipment page `onclinic.ru/about/equipment/smas-lifting-na-apparate-ultraformer/`,
built in the **same** ОН КЛИНИК markup. **Content is 1:1 (verbatim)** from the
source (supplied by the user as text + a Google Doc, since the environment's egress
allowlist blocks `onclinic.ru` directly). Nothing is paraphrased or invented.

| File | Purpose |
|------|---------|
| `ultraformer.html` | The page — verbatim copy laid into design-system components. No JS (this page has no tabs/accordion/slider). |
| `css/ultraformer.css` | Page-specific layout that composes the shared components (prose blocks, image+text split, step grid, hero-serif modifier). |
| `assets/images/uf-real-device.jpg`, `uf-real-doctor.jpg` | **Original photos** from the source Google Doc — the real Ultraformer III unit and a cosmetologist with it. |
| `assets/images/uf2-hero.jpg` | Hero portrait, generated to match the Figma photo style (the doc had no hero image). |

Section order follows the source exactly: Hero → intro → Что такое Ultraformer →
Преимущества → Какие проблемы решает → Подготовка → Как проходит процедура (5 steps)
→ Противопоказания → Восстановление → Советы косметолога → Преимущества в ОН КЛИНИК → CTA.

## Styles from the Figma (file `WMlLVMRQKqWmjZvlLfEEmG`)

Pulled via the Figma MCP (the egress block doesn't affect MCP):
- **Hero H1 = Tenor Sans Regular 80/80, −0.32px** — taken from the Figma hero
  (`node 1527:7`), *not* the Manrope/display face. Applied via `.oc-hero__h1--serif`.
- **Photo style** matched to the Figma central photo: warm **beige seamless studio**,
  soft **caustic/prism light**, warm skin tones, subject right with negative space left.

## Fonts are now self-hosted

`tokens/fonts.css` was switched from a Google `@import` to **self-hosted `.ttf`**
files under `assets/fonts/` (17 files). Benefits: the site is fully self-contained
(no network round-trip) and renders identically everywhere. Confirmed **Tenor Sans
covers Cyrillic** — the export's "Latin-only" note was wrong, so headings render in
true Tenor Sans, not a serif fallback.

## Images

- **Device + doctor photos are the originals** embedded in the source Google Doc,
  extracted by exporting the doc to `.docx` and unzipping `word/media/`.
- **Hero portrait** is generated with Google's **`gemini-3.1-flash-image`
  (Nano Banana 2)** via the Generative Language REST API (key supplied in chat),
  prompted to match the Figma photo style above (the doc had no hero image).

> Note: there is **no "Gemini 3.5 omni"** model. Image models on this key:
> `gemini-3-pro-image` (Nano Banana Pro), `gemini-3.1-flash-image` / `-lite`
> (Nano Banana 2), `gemini-2.5-flash-image` (Nano Banana), Imagen 4 (deprecated).
> Nano Banana 2 was used; Nano Banana Pro is available for higher fidelity.

## Caveats
- The **device and doctor photos are the real originals** from the source doc; only
  the **hero portrait** is AI-generated (styled to the Figma).
- The **CTA** links to the real promo `plastica.onclinic.ru/actions/13869/` from the source.
- The blepharoplasty `index.html` hero still uses the display face (its own export
  decision); only this page's hero was corrected to Tenor Sans to match the Figma.
