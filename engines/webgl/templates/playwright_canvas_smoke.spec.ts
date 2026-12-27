import { test, expect } from '@playwright/test';

/**
 * Automated Canvas Boot, Input, FPS & Visual Legibility Smoke Test.
 * Run against `npm run preview` (default http://localhost:4173).
 */
test('game boots, renders visible canvas, handles input, and holds frame loop', async ({ page }) => {
  const errors: string[] = [];
  page.on('pageerror', (err) => errors.push(err.message));
  page.on('console', (msg) => {
    if (msg.type() === 'error') errors.push(msg.text());
  });

  await page.goto(process.env.GAME_URL ?? 'http://localhost:4173');
  const canvas = page.locator('canvas').first();
  await expect(canvas).toBeVisible();

  // 1. Capture title screen for HUD legibility inspection
  await page.screenshot({ path: 'artifacts/01-title.png' });

  // 2. Start game and drive real keyboard movement
  await page.keyboard.press('Enter');
  await page.keyboard.down('ArrowRight');
  await page.waitForTimeout(500);
  await page.keyboard.up('ArrowRight');
  await page.screenshot({ path: 'artifacts/02-gameplay.png' });

  // 3. Measure animation frame pacing over 600ms
  const frames = await page.evaluate(() =>
    new Promise<number>((resolve) => {
      let count = 0;
      const start = performance.now();
      function step(now: number) {
        count++;
        if (now - start >= 600) resolve(count);
        else requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    })
  );

  expect(errors, 'Zero runtime or console errors').toEqual([]);
  expect(frames, 'Canvas animation loop is alive').toBeGreaterThan(10);
});
