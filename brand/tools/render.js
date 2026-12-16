const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const B = path.resolve(__dirname, '..');
const read = p => fs.readFileSync(path.join(B, p), 'utf8');
const wm = JSON.parse(fs.readFileSync(path.join(__dirname, 'wordmark.json'), 'utf8'));

async function shot(page, html, w, h, out, transparent = true) {
  await page.setViewportSize({ width: w, height: h });
  await page.setContent(`<!doctype html><html><head><style>html,body{margin:0;width:${w}px;height:${h}px;overflow:hidden;background:transparent}svg{display:block}</style></head><body>${html}</body></html>`);
  fs.mkdirSync(path.dirname(path.join(B, out)), { recursive: true });
  await page.screenshot({ path: path.join(B, out), omitBackground: transparent });
}
const sized = (svg, w, h, style = '') => svg.replace('<svg ', `<svg width="${w}" height="${h}" style="${style}" `).replace(/ width="1024" height="1024"/, '');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 1 });
  // app icons
  for (const f of ['aether', 'common', 'rare', 'mythic']) {
    const s = read(`app-icon/deckhand-icon-${f}.svg`);
    await shot(page, sized(s, 1024, 1024), 1024, 1024, `app-icon/png/deckhand-icon-${f}-1024.png`, false);
  }
  const ai = read('app-icon/deckhand-icon-aether.svg');
  for (const n of [512, 192, 180, 48]) await shot(page, sized(ai, n, n), n, n, `app-icon/png/deckhand-icon-aether-${n}.png`, false);
  const fav = read('app-icon/favicon.svg');
  for (const n of [32, 64]) await shot(page, sized(fav, n, n), n, n, `app-icon/png/favicon-${n}.png`);
  // marks
  for (const f of ['aether', 'common', 'rare', 'mythic']) {
    await shot(page, sized(read(`logo/deckhand-mark-${f}.svg`), 1024, 1024), 1024, 1024, `logo/png/deckhand-mark-${f}-1024.png`);
  }
  await shot(page, `<div style="color:#FFFFFF">${sized(read('logo/deckhand-mark-mono.svg'), 512, 512)}</div>`, 512, 512, 'logo/png/deckhand-mark-white-512.png');
  await shot(page, `<div style="color:#0C102B">${sized(read('logo/deckhand-mark-mono.svg'), 512, 512)}</div>`, 512, 512, 'logo/png/deckhand-mark-midnight-512.png');
  // lockups (height 200)
  for (const v of ['on-dark', 'on-light']) {
    const s = read(`logo/deckhand-lockup-${v}.svg`);
    const vb = s.match(/viewBox="([^"]+)"/)[1].split(' ').map(Number);
    const h = 200, w = Math.round(vb[2] / vb[3] * h);
    await shot(page, sized(s, w, h), w, h, `logo/png/deckhand-lockup-${v}.png`);
  }
  // glyphs
  for (const f of fs.readdirSync(path.join(B, 'icons/svg'))) {
    const s = read(`icons/svg/${f}`); const base = f.replace('.svg', '');
    for (const [name, col] of [['white', '#FFFFFF'], ['midnight', '#0C102B'], ['aether', '#52D9D6']])
      await shot(page, `<div style="color:${col}">${sized(s, 96, 96)}</div>`, 96, 96, `icons/png/${base}-${name}-96.png`);
  }
  // atmosphere backgrounds
  const atm = (dark) => `<div style="width:100%;height:100%;background:${dark
      ? 'radial-gradient(90% 60% at 50% 0%, #2C3263 0%, #131738 42%, #0B0D1A 80%)'
      : 'radial-gradient(90% 60% at 50% 0%, #CFFAF4 0%, #EEF0FA 42%, #F6F7FB 80%)'}"></div>`;
  await shot(page, atm(true), 2560, 1440, 'graphics/atmosphere-dark-2560x1440.png', false);
  await shot(page, atm(false), 2560, 1440, 'graphics/atmosphere-light-2560x1440.png', false);
  // share image
  const lock = read('logo/deckhand-lockup-on-dark.svg').replace('<svg ', '<svg style="height:84px;width:auto;align-self:flex-start" ');
  const og = `<div style="width:1200px;height:630px;box-sizing:border-box;padding:88px 96px;display:flex;flex-direction:column;justify-content:space-between;
    background:radial-gradient(80% 75% at 78% 20%, rgba(82,217,214,.18) 0%, rgba(82,217,214,0) 60%), linear-gradient(180deg,#2C3263 0%,#0C102B 75%);font-family:Inter,system-ui,sans-serif;color:#EEF0F7;position:relative;overflow:hidden">
    ${lock}
    <div><div style="font-size:64px;line-height:72px;font-weight:700;letter-spacing:-1.4px;max-width:820px">Your decks, collection &amp; playgroup, in the cloud.</div>
    <div style="font-size:26px;color:#B3B8CF;margin-top:20px">iPhone · iPad · Mac · Android</div></div>
    <svg viewBox="0 0 100 100" style="position:absolute;right:96px;bottom:96px;width:64px;height:64px;color:#52D9D6" aria-hidden="true"><path fill="currentColor" d="M50 8c3 24 17 38 42 42-25 4-39 18-42 42-3-24-17-38-42-42 25-4 39-18 42-42Z"/></svg></div>`;
  await shot(page, og, 1200, 630, 'graphics/og-image-1200x630.png', false);
  await browser.close();
  console.log('rendered');
})();
