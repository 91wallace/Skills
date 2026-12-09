import { chromium } from '@playwright/test';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { resolve } from 'node:path';

// Run with Vite listening on 4173. Captures the real React/Motion implementation.
const browser = await chromium.launch();
const output = resolve('test-results/capture');
await mkdir(output, { recursive: true });
const context = await browser.newContext({ viewport: { width: 960, height: 600 }, deviceScaleFactor: 1, reducedMotion: 'no-preference', recordVideo: { dir: output, size: { width: 960, height: 600 } } });
const page = await context.newPage();
await page.goto('http://127.0.0.1:4173');
await page.waitForTimeout(500);
await page.screenshot({ path: resolve('../../assets/demo-poster.png') });
const actions = new Map([
  [8, () => page.getByRole('tab', { name: 'Animate', exact: true }).click()],
  [22, () => page.getByRole('button', { name: 'Open details' }).click()],
  [48, () => page.keyboard.press('Escape')],
  [60, () => page.getByRole('tab', { name: 'Validate', exact: true }).click()],
  [74, () => page.getByRole('button', { name: 'Save interaction' }).click()],
  [99, () => page.getByRole('tab', { name: 'Inspect', exact: true }).click()],
  [110, () => page.getByRole('button', { name: 'Reset example' }).click()],
]);
const timestamps = [];
for (let frame = 0; frame < 128; frame++) {
  if (actions.has(frame)) await actions.get(frame)();
  await page.waitForTimeout(50);
  await page.screenshot({ path: resolve(output, `${String(frame).padStart(3, '0')}.png`) });
  timestamps.push(Date.now());
}
const durations = timestamps.map((time, i) => i + 1 < timestamps.length ? timestamps[i + 1] - time : 50);
const metadata = JSON.stringify({
  source: 'src.jsx', viewport: '960x600', frames: 128, durations,
  sourceSha256: createHash('sha256').update(await readFile('src.jsx')).digest('hex'),
  method: 'Real-time Chromium rendering with Playwright video and screenshots; 50 ms minimum sampling delay plus capture overhead',
  note: 'Scripted documentation capture, not a frame-rate or performance benchmark',
}, null, 2) + '\n';
await writeFile(resolve(output, 'capture.json'), metadata);
await writeFile(resolve('../../assets/capture.json'), metadata);
await context.close();
await page.video().saveAs(resolve('../../assets/motion-demo.webm'));
await browser.close();
