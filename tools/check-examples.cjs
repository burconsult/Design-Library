// Optional local proof. Pass --capture to refresh the images linked from the READMEs.
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const root = path.join(__dirname, '..');
const capture = process.argv.includes('--capture');

async function shot(page, name) {
  if (capture) {
    await page.locator('main').screenshot({
      path: path.join(root, 'docs', name + '.jpg'), quality: 94,
    });
  }
}

async function checkLayout(page) {
  const problem = await page.evaluate(() => {
    const { clientWidth: width, scrollWidth } = document.documentElement;
    if (scrollWidth > width) return 'Horizontal overflow at ' + width;
    for (const el of document.querySelectorAll('img, h1, dd, button, a')) {
      const box = el.getBoundingClientRect();
      if (!box.width) continue;
      if (box.left < -1 || box.right > width + 1) return 'Clipped ' + el.outerHTML;
      if (el.matches('img') && !el.naturalWidth) return 'Image failed to load';
    }
    const title = document.querySelector('article:target h1') || document.querySelector('article h1');
    if (title) {
      const image = title.closest('article').querySelector('img').getBoundingClientRect();
      const range = document.createRange();
      range.selectNodeContents(title);
      const text = range.getBoundingClientRect();
      if (text.right > image.left && text.bottom > image.top) return 'Title covers the bird';
    }
  });
  assert.equal(problem, undefined);
}

async function verify(browser, width, large = false) {
  const phone = width <= 390;
  const page = await browser.newPage({
    viewport: { width, height: phone ? 844 : 900 }, deviceScaleFactor: phone ? 2 : 1,
    hasTouch: phone, offline: true, reducedMotion: 'reduce',
  });
  page.setDefaultTimeout(4000);
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  page.on('requestfailed', request => errors.push(request.url()));
  async function open(name) {
    const url = pathToFileURL(path.join(root, 'examples', name, 'index.html'));
    await page.goto(url.href);
    if (large) await page.evaluate(() => { document.documentElement.style.fontSize = '200%'; });
    await checkLayout(page);
  }

  await open('pelagic');
  const article = page.getByRole('article');
  assert.equal(await article.getAttribute('id'), 'puffin');
  if (width === 1500) await shot(page, 'pelagic');
  if (width === 390) await shot(page, 'puffin-phone');
  await page.keyboard.press('Tab');
  assert.equal(await page.evaluate(() => document.activeElement.hash), '#gannet');
  await page.keyboard.press('Enter');
  await page.waitForURL(/#gannet$/);
  assert.equal(await article.getAttribute('id'), 'gannet');
  await checkLayout(page);
  if (width === 390) await shot(page, 'gannet-phone');
  if (phone) await page.getByRole('link').tap();
  else {
    await page.keyboard.press('Tab');
    await page.keyboard.press('Enter');
  }
  await page.waitForURL(/#puffin$/);
  await page.goBack();
  assert.equal(await article.getAttribute('id'), 'gannet');

  await open('courtyard');
  const slider = page.getByRole('slider');
  const expectCut = async percent => {
    assert.equal(await slider.inputValue(), String(percent));
    assert.equal(await page.locator('.view').evaluate(el => el.style.getPropertyValue('--cut')), percent + '%');
    assert.equal(await page.locator('.divider').isVisible(), percent > 0 && percent < 100);
  };
  await expectCut(50);
  if (width === 1200) await shot(page, 'courtyard');
  await slider.press('ArrowRight');
  await expectCut(51);
  await slider.press('Home');
  await expectCut(0);
  await slider.press('End');
  await expectCut(100);
  for (const [name, cut] of [['Bounce', 0], ['Direct', 100], ['Split', 50]]) {
    const button = page.getByRole('button', { name });
    if (phone) await button.tap();
    else await button.click();
    assert.equal(await button.getAttribute('aria-pressed'), 'true');
    await expectCut(cut);
  }
  const box = await page.locator('.view').boundingBox();
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
  await page.mouse.down();
  await page.mouse.move(box.x + box.width / 4, box.y + box.height / 2);
  await page.mouse.up();
  await expectCut(25);

  await open('night-garden');
  const poster = page.locator('.print');
  const hours = page.getByRole('radio');
  async function expectHour(index) {
    assert.equal(await hours.nth(index).isChecked(), true);
    const state = await hours.nth(index).getAttribute('id');
    assert.equal(await poster.locator('.caption span:visible').getAttribute('class'), state);
    assert.equal(await poster.locator('svg .' + state).isVisible(), true);
    for (const name of ['early', 'mid', 'late'].filter(name => name !== state)) {
      assert.equal(await poster.locator('svg .' + name).isVisible(), false);
    }
    await checkLayout(page);
  }
  await expectHour(2);
  if (width === 1200) await shot(page, 'night-garden');
  await hours.nth(2).press('ArrowLeft');
  await expectHour(1);
  if (phone) await hours.first().tap();
  else await hours.first().click();
  await expectHour(0);
  await hours.first().press('ArrowLeft');
  await expectHour(2);
  await page.getByLabel('Show proportions').check();
  const columns = await page.locator('.guide b').evaluateAll(cells =>
    cells.map(cell => cell.getBoundingClientRect().width));
  assert.ok(Math.abs(columns[1] / columns[0] - 1.618) < 0.01);
  await page.getByLabel('Greyscale').check();
  assert.equal(await page.locator('main').evaluate(el => getComputedStyle(el).filter), 'grayscale(1)');
  await checkLayout(page);
  assert.deepEqual(errors, []);
  await page.close();
  console.log('Passed three examples at ' + width + 'px' + (large ? ' with a doubled root text size' : ''));
}

(async () => {
  const browser = await chromium.launch({ channel: 'chromium' });
  try {
    for (const width of [320, 390, 512, 768, 879, 880, 1200, 1500]) await verify(browser, width);
    await verify(browser, 320, true);
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
