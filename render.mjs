import { fileURLToPath } from 'node:url';
import puppeteer from '/home/hatch/.makefun/shot-tools/node_modules/puppeteer/lib/puppeteer/puppeteer.js';

const browser = await puppeteer.launch({
  headless: 'shell',
  pipe: true,
  args: ['--no-sandbox', '--no-zygote', '--single-process', '--disable-gpu'],
});

try {
  const page = await browser.newPage();
  await page.setViewport({ width: 1024, height: 1024, deviceScaleFactor: 1 });
  await page.setOfflineMode(true);
  await page.goto(new URL('front.html', import.meta.url).href, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready.then(() => undefined));
  const entryPath = fileURLToPath(new URL('entry.png', import.meta.url));
  await page.screenshot({ path: entryPath, type: 'png' });
} finally {
  await browser.close();
}
