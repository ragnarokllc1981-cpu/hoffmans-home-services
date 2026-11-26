// Render GBP images and print PDFs. Run from repo root after make_vector_logo.py:
//   CHROME="C:/Program Files/Google/Chrome/Application/chrome.exe" node docs/gbp-photos/render.mjs
// Writes hoffmans-logo.png (1000x1000, from the colour SVG), hoffmans-cover.png (1600x900, from brand.html)
// and vector/*.pdf (one page each, exact logo size, vector).
import puppeteer from 'puppeteer-core';
import { pathToFileURL } from 'node:url';
import { readdirSync } from 'node:fs';
import path from 'node:path';
const dir = 'docs/gbp-photos';
const url = (f) => pathToFileURL(path.resolve(dir, f)).href;
const b = await puppeteer.launch({ executablePath: process.env.CHROME, headless: true });
const p = await b.newPage();
await p.setViewport({ width: 1000, height: 1000 });
await p.goto(url('vector/hoffmans-logo-color.svg'));
await p.screenshot({ path: `${dir}/hoffmans-logo.png`, clip: { x: 0, y: 0, width: 1000, height: 1000 } });
await p.setViewport({ width: 1600, height: 1000 });
await p.goto(url('brand.html'), { waitUntil: 'networkidle0' });
await p.evaluate(() => document.fonts.ready);
await (await p.$('#cover')).screenshot({ path: `${dir}/hoffmans-cover.png` });
for (const f of readdirSync(`${dir}/vector`).filter((f) => f.endsWith('.svg'))) {
  await p.goto(url(`vector/${f}`));
  await p.pdf({ path: `${dir}/vector/${f.replace('.svg', '.pdf')}`, width: '1000px', height: '1000px', printBackground: true, pageRanges: '1' });
}
await b.close();
