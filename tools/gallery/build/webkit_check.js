// Runs the gallery in Playwright's WebKit build: as a page of its own at desktop size, as a page of its
// own with the iPhone 15 settings, and inside a frame on another origin.
// Usage: node webkit_check.js <path to the playwright package> <gallery address> <address of the page that holds the frame>
const { webkit, devices } = require(process.argv[2]);
const base = process.argv[3];
const outer = process.argv[4];

const watch = (pg, errs) => {
  pg.on('console', (m) => { if (m.type() === 'error') errs.push('console: ' + m.text().slice(0, 140)); });
  pg.on('pageerror', (e) => errs.push('pageerror: ' + String(e).slice(0, 160)));
};
const act = (fr) => fr.evaluate(() => {
  const a = document.activeElement;
  return a ? (a.id ? '#' + a.id : a.tagName.toLowerCase() + (a.className ? '.' + String(a.className).split(' ')[0] : '')) : 'none';
});
const st = (fr) => fr.evaluate(() => {
  const im = document.querySelector('#lb-img');
  return {
    open: document.querySelector('#lightbox').open,
    title: document.querySelector('#lb-title').textContent.trim().slice(0, 26),
    from: im.dataset.from,
    nat: im.naturalWidth + 'x' + im.naturalHeight,
    zoom: document.querySelector('#lb-stage').classList.contains('is-zoom'),
  };
});
const waitRemote = async (pg, fr) => {
  const t = Date.now();
  for (let i = 0; i < 60; i++) {
    await pg.waitForTimeout(100);
    const s = await st(fr);
    if (s.from === 'remote') return s.nat + ' from remote after ' + (Date.now() - t) + ' ms';
  }
  return 'original not shown in 6 s (' + JSON.stringify(await st(fr)) + ')';
};

async function desk(browser, framed) {
  const L = []; const errs = [];
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const pg = await ctx.newPage(); watch(pg, errs);
  const label = framed ? 'inside a frame on another origin, 1440 by 800' : 'page of its own, 1440 by 900';
  await pg.goto(framed ? outer + '?' + encodeURIComponent(base + '#start') : base + '#start', { waitUntil: 'load' });
  await pg.waitForTimeout(1800);
  const fr = framed ? pg.frames().find((f) => f !== pg.mainFrame()) : pg.mainFrame();
  if (!fr || !(await fr.evaluate(() => !!document.querySelector('#lede-total')).catch(() => false))) {
    L.push(label + ': the gallery did not load; ' + JSON.stringify(errs.slice(0, 4)));
    await ctx.close(); return L;
  }
  L.push(label + ': lede ' + await fr.evaluate(() => document.querySelector('#lede-total').textContent) +
    ', top window ' + await fr.evaluate(() => window === window.top) +
    ', clipboard interface present ' + await fr.evaluate(() => !!(navigator.clipboard && navigator.clipboard.writeText)) +
    ', console errors after load ' + errs.length + ' ' + JSON.stringify(errs.slice(0, 3)));
  const counts = [];
  const n = await fr.evaluate(() => document.querySelectorAll('#tabs button').length);
  for (let i = 0; i < n; i++) {
    await fr.locator('#tabs button').nth(i).click(); await pg.waitForTimeout(350);
    counts.push(await fr.evaluate(() => location.hash + ' ' + document.querySelectorAll('#main .grid > li').length));
  }
  L.push('views by tab: ' + counts.join(', '));
  await fr.locator('#tabs button').nth(7).click(); await pg.waitForTimeout(900);
  // The second block of the view is the first one with several rows of pictures.
  await fr.evaluate(() => document.querySelectorAll('#main .grid')[1].scrollIntoView({ block: 'start' })); await pg.waitForTimeout(1500);
  L.push('small pictures in view after scrolling to the second block: ' + await fr.evaluate(() => {
    const ims = [...document.querySelectorAll('#main .grid > li img')].filter((im) => { const r = im.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight; });
    return ims.filter((im) => im.complete && im.naturalWidth > 0).length + ' of ' + ims.length + ' loaded (' + (ims[0] ? ims[0].naturalWidth + 'x' + ims[0].naturalHeight + ', ' + ims[0].currentSrc.split('.').pop() : '') + ')';
  }) + '; columns ' + await fr.evaluate(() => new Set([...document.querySelectorAll('#main .grid')[1].children].map((x) => Math.round(x.getBoundingClientRect().left))).size) +
    '; sideways scroll ' + await fr.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth));
  await fr.locator('#q').fill('arbalest'); await pg.waitForTimeout(500);
  L.push('search arbalest: ' + await fr.evaluate(() => document.querySelectorAll('#main .grid > li').length) + ' tiles');
  await fr.locator('#q').fill(''); await pg.waitForTimeout(400);
  await fr.locator('#tabs button').nth(7).click(); await pg.waitForTimeout(400);
  await fr.locator('.tile__open[data-code="AL187"]').first().click(); await pg.waitForTimeout(800);
  L.push('large view by click: ' + JSON.stringify(await st(fr)) + ', focus ' + await act(fr) + ', dialog box ' + await fr.evaluate(() => { const r = document.querySelector('#lightbox').getBoundingClientRect(); return Math.round(r.width) + 'x' + Math.round(r.height) + ' in ' + innerWidth + 'x' + innerHeight; }));
  await pg.keyboard.press('z');
  L.push('zoom by key: ' + await waitRemote(pg, fr));
  await pg.keyboard.press('z'); await pg.waitForTimeout(250);
  await pg.keyboard.press('ArrowRight'); await pg.waitForTimeout(500); L.push('right arrow: ' + (await st(fr)).title);
  await fr.locator('#lb-star').click(); await pg.waitForTimeout(200);
  const popP = ctx.waitForEvent('page', { timeout: 6000 }).catch(() => null);
  await fr.locator('#lb-full').click(); const pop = await popP;
  if (pop) { await pop.waitForLoadState('load').catch(() => {}); L.push('full-size link: new tab at ' + pop.url().slice(0, 40) + '…'); await pop.close(); } else L.push('full-size link: no new tab opened');
  await fr.locator('#lb-copy').click(); await pg.waitForTimeout(400);
  const want1 = await fr.evaluate(() => document.querySelector('#lb-url').value);
  L.push('Copy link: message "' + await fr.evaluate(() => document.querySelector('#toast').textContent) + '", focus after it ' + await act(fr) + ', leftover textareas ' + await fr.evaluate(() => document.querySelectorAll('textarea[aria-hidden]').length));
  await pg.keyboard.press('Escape'); await pg.waitForTimeout(350);
  L.push('Escape: open ' + (await st(fr)).open + ', focus ' + await act(fr) + ' ' + await fr.evaluate(() => (document.activeElement.dataset || {}).code || ''));
  if (framed) {
    await pg.locator('#paste').click(); await pg.keyboard.press('Control+V'); await pg.waitForTimeout(300);
    const got = await pg.evaluate(() => document.querySelector('#paste').value);
    L.push('pasted outside the frame equals the link: ' + (got === want1) + ' (' + got.length + ' characters)');
  } else {
    await fr.locator('#q').click(); await pg.keyboard.press('Control+V'); await pg.waitForTimeout(300);
    const got = await fr.evaluate(() => document.querySelector('#q').value);
    L.push('pasted into the search box equals the link: ' + (got === want1) + ' (' + got.length + ' characters)');
    await fr.locator('#q').fill(''); await pg.waitForTimeout(300);
  }
  await fr.locator('#open-picks').click(); await pg.waitForTimeout(500);
  const f2 = await act(fr);
  await fr.locator('#picks-copy').click(); await pg.waitForTimeout(400);
  const want2 = await fr.evaluate(() => document.querySelector('#picks-text').value);
  L.push('picks panel: focus on open ' + f2 + '; Copy codes: message "' + await fr.evaluate(() => document.querySelector('#toast').textContent) + '", focus after it ' + await act(fr) + '; picks text ' + JSON.stringify(want2));
  if (framed) {
    await pg.evaluate(() => { document.querySelector('#paste').value = ''; });
    await pg.locator('#paste').click(); await pg.keyboard.press('Control+V'); await pg.waitForTimeout(300);
    const got = await pg.evaluate(() => document.querySelector('#paste').value);
    L.push('pasted outside the frame equals the picks text: ' + (got === want2) + ' ' + JSON.stringify(got.slice(0, 50)));
    await fr.locator('#picks-close').click(); await pg.waitForTimeout(300);
  } else {
    await pg.keyboard.press('Escape'); await pg.waitForTimeout(300);
    L.push('Escape: picks open ' + await fr.evaluate(() => document.querySelector('#picks').open) + ', focus ' + await act(fr));
  }
  L.push('address ' + await fr.evaluate(() => location.hash) + '; console errors in all ' + errs.length + ' ' + JSON.stringify(errs.slice(0, 5)));
  await ctx.close();
  return L;
}

async function phone(browser) {
  const L = []; const errs = [];
  const ctx = await browser.newContext({ ...devices['iPhone 15'] });
  const pg = await ctx.newPage(); watch(pg, errs);
  await pg.goto(base + '#faewing', { waitUntil: 'load' }); await pg.waitForTimeout(1500);
  L.push('iPhone 15 settings (' + await pg.evaluate(() => innerWidth + ' by ' + innerHeight + ', pixel ratio ' + devicePixelRatio) + '): view ' + await pg.evaluate(() => location.hash + ' ' + document.querySelectorAll('#main .grid > li').length + ' tiles') +
    ', columns ' + await pg.evaluate(() => new Set([...document.querySelectorAll('#main .grid')[1].children].map((x) => Math.round(x.getBoundingClientRect().left))).size) +
    ', sideways scroll ' + await pg.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth));
  await pg.locator('.tile__open[data-code="FW186"]').first().tap(); await pg.waitForTimeout(900);
  L.push('tile tap: ' + JSON.stringify(await st(pg.mainFrame())) + ', dialog box ' + await pg.evaluate(() => { const r = document.querySelector('#lightbox').getBoundingClientRect(); return Math.round(r.width) + 'x' + Math.round(r.height) + ' in ' + innerWidth + 'x' + innerHeight; }) + ', sideways scroll ' + await pg.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth));
  await pg.locator('#lb-star').tap(); await pg.waitForTimeout(250);
  await pg.locator('#lb-img').tap(); L.push('tap to zoom: ' + await waitRemote(pg, pg.mainFrame()));
  await pg.locator('#lb-img').tap(); await pg.waitForTimeout(300);
  await pg.locator('#lb-next').tap(); await pg.waitForTimeout(500); L.push('next: ' + (await st(pg.mainFrame())).title);
  await pg.locator('#lb-close').tap(); await pg.waitForTimeout(350);
  await pg.locator('#open-picks').tap(); await pg.waitForTimeout(500);
  await pg.locator('#picks-copy').tap(); await pg.waitForTimeout(400);
  L.push('picks: text ' + JSON.stringify(await pg.evaluate(() => document.querySelector('#picks-text').value)) + '; Copy codes: message "' + await pg.evaluate(() => document.querySelector('#toast').textContent) + '"');
  await pg.locator('#picks-clear').tap(); await pg.waitForTimeout(300);
  L.push('Clear all asks first: ' + await pg.evaluate(() => !!document.querySelector('#picks-clear-yes')));
  await pg.locator('#picks-clear-yes').tap(); await pg.waitForTimeout(300);
  L.push('after the answer: picks ' + await pg.evaluate(() => document.querySelector('#picks-n').textContent.trim()) + '; console errors ' + errs.length + ' ' + JSON.stringify(errs.slice(0, 5)));
  await ctx.close();
  return L;
}

(async () => {
  const t0 = Date.now();
  const browser = await webkit.launch();
  console.log('WebKit ' + browser.version() + ' (Playwright build, Linux), started ' + new Date(t0).toISOString().slice(11, 19) + ' UTC');
  for (const run of [() => desk(browser, false), () => phone(browser), () => desk(browser, true)]) {
    try { console.log((await run()).join('\n')); } catch (e) { console.log('STOPPED: ' + String(e).slice(0, 400)); }
    console.log('--');
  }
  await browser.close();
  console.log((Date.now() - t0) + ' ms');
})();
