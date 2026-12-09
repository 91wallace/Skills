import { test, expect } from '@playwright/test';

test('drawer reverses, exits and restores keyboard focus', async ({ page }) => {
  await page.goto('/');
  const trigger = page.getByRole('button', { name: 'Open details' });
  await trigger.click();
  await expect(page.getByRole('complementary', { name: 'Animation details' })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Close details' })).toBeFocused();
  expect(await page.locator('.drawer-stage').evaluate(node => node.scrollLeft)).toBe(0);
  await page.keyboard.press('Escape');
  await expect(trigger).toBeFocused();
  await trigger.click();
  await page.keyboard.press('Escape');
  await expect(page.getByRole('complementary')).toHaveCount(0);
  await expect(trigger).toHaveAttribute('aria-expanded', 'false');
});

test('tabs support arrow keys and button feedback announces state', async ({ page }) => {
  await page.goto('/');
  await page.getByRole('tab', { name: 'Inspect' }).focus();
  await page.keyboard.press('ArrowRight');
  await expect(page.getByRole('tab', { name: 'Animate' })).toBeFocused();
  await expect(page.getByRole('tab', { name: 'Animate' })).toHaveAttribute('aria-selected', 'true');
  await expect(page.getByRole('tabpanel')).toContainText('Make the transition belong.');
  await page.getByRole('button', { name: 'Save interaction' }).click();
  await expect(page.getByRole('status')).toContainText('Interaction saved');
});

test('reduced motion responds to preference changes and preserves interaction', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.goto('/');
  await expect(page.getByTestId('motion-preference')).toHaveText('Reduced motion: on');
  await page.getByRole('button', { name: 'Open details' }).click();
  await expect(page.getByRole('complementary')).toHaveCSS('transform', 'none');
  await page.keyboard.press('Escape');
  await expect(page.getByRole('complementary')).toHaveCount(0);
  await page.emulateMedia({ reducedMotion: 'no-preference' });
  await expect(page.getByTestId('motion-preference')).toHaveText('Reduced motion: follows system');
});

test('mobile layout has no horizontal overflow', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('/');
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
  await page.getByRole('button', { name: 'Open details' }).click();
  await expect(page.getByRole('complementary')).toBeVisible();
  await expect(page.getByRole('complementary')).toHaveCSS('opacity', '1');
  await page.screenshot({ path: 'test-results/mobile.png', fullPage: true });
});
