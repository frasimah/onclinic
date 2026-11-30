// Проверка страниц в headless Chromium: снимки во всю высоту + поиск горизонтального переполнения и ошибок консоли.
// node tools/shoot.js <папка> <url> [ширины через запятую]
const { chromium } = require('/Users/alexandr/realty_scrapper/intercoat-next/node_modules/playwright');
const out = process.argv[2] || '.';
const url = process.argv[3] || 'http://localhost:8090/';
const widths = (process.argv[4] || '1920,1440,1024,768,390').split(',').map(Number);
(async () => {
  const browser = await chromium.launch({ executablePath: '/Users/alexandr/Library/Caches/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-mac-arm64/chrome-headless-shell' });
  for (const w of widths) {
    const ctx = await browser.newContext({ viewport: { width: w, height: w < 768 ? 844 : 900 }, deviceScaleFactor: 1, isMobile: w < 768, hasTouch: w < 768 });
    await ctx.addInitScript(() => { try { localStorage.setItem('cookie-ok', '1'); } catch (e) {} }); // плашка cookie не мешает снимкам
    const page = await ctx.newPage();
    const errs = [];
    page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    page.on('response', r => { if (r.status() >= 400) errs.push(r.status() + ' ' + r.url()); });
    await page.goto(url, { waitUntil: 'networkidle' });
    await page.evaluate(async () => { document.documentElement.style.scrollBehavior = 'auto'; for (let y = 0; y < document.body.scrollHeight; y += 400) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 50)); } window.scrollTo(0, 0); });
    await page.waitForTimeout(1500);
    await page.evaluate(() => { document.querySelectorAll('[data-reveal]').forEach(e => e.classList.add('is-in')); });
    await page.waitForTimeout(1000);
    await page.screenshot({ path: `${out}/full-${w}.png`, fullPage: true });
    const ov = await page.evaluate(() => { const W = document.documentElement.clientWidth; const bad = []; document.querySelectorAll('body *').forEach(el => { const r = el.getBoundingClientRect(); if (r.width && r.right > W + 1 && !el.closest('.track, [data-track], .stats, .dirs, .docs, .tabs__list, .mmenu, .lightbox, .hero__media')) bad.push((typeof el.className === 'string' ? el.className : el.tagName) + ':' + Math.round(r.right)); }); return { W, sw: document.documentElement.scrollWidth, bad: bad.slice(0, 12) }; });
    console.log(w, JSON.stringify(ov), errs.length ? 'ERR ' + errs.join(' | ') : 'no errors');
    await ctx.close();
  }
  await browser.close();
})();
