import { expect, test } from '@playwright/test';

if (process.env.PLAYWRIGHT_BASE_URL) {
  test.use({ baseURL: process.env.PLAYWRIGHT_BASE_URL });
}

const preview = '/tests/simulation-preview.html';

test('runs the fixed case and prevents repeat submissions while pending', async ({
  page,
}) => {
  await page.goto(preview);
  const run = page.getByRole('button', { name: '运行仿真' });
  await expect(page.getByText('页面预览 · 模拟数据')).toBeVisible();
  await expect(page.getByText('固定小型电网（示例）')).toBeVisible();
  await expect(page.getByRole('table')).toHaveCount(0);

  await run.click();

  await expect(run).toBeDisabled();
  await expect(page.getByText('正在运行仿真')).toBeVisible();
  await expect(page.getByText('仿真已收敛。')).toBeVisible();
  await expect(
    page.getByRole('columnheader', { name: '电压（p.u.）' }),
  ).toBeVisible();
  await expect(
    page.getByRole('columnheader', { name: '负载率（%）' }),
  ).toBeVisible();
  await expect(
    page.getByRole('cell', { name: '1.021', exact: true }),
  ).toBeVisible();
  await expect(
    page.getByRole('cell', { name: '42.6', exact: true }),
  ).toBeVisible();
  await expect(run).toBeEnabled();
});

test('clears previous results as soon as another calculation starts', async ({
  page,
}) => {
  await page.goto(preview + '?outcome=retry');
  const run = page.getByRole('button', { name: '运行仿真' });
  await run.click();
  await expect(
    page.getByRole('cell', { name: '1.021', exact: true }),
  ).toBeVisible();

  await run.click();

  await expect(page.getByText('正在运行仿真')).toBeVisible();
  await expect(page.getByRole('table')).toHaveCount(0);
  await expect(page.getByText('仿真运行失败，请重试。')).toBeVisible();
  await expect(page.getByRole('table')).toHaveCount(0);
  await expect(run).toBeEnabled();
});

for (const [outcome, message] of [
  ['forbidden', '当前账号没有运行仿真的权限。'],
  ['timeout', '仿真请求超时，请重试。'],
  ['nonconverged', '仿真未收敛。'],
]) {
  test(`reports ${outcome} without showing result tables`, async ({ page }) => {
    await page.goto(preview + '?outcome=' + outcome);
    const run = page.getByRole('button', { name: '运行仿真' });
    await run.click();

    await expect(page.getByText(message)).toBeVisible();
    await expect(page.getByRole('table')).toHaveCount(0);
    await expect(run).toBeEnabled();
  });
}

test('supports keyboard operation and keeps both tables in a narrow viewport', async ({
  page,
}) => {
  const width = 390;
  await page.setViewportSize({ width, height: 844 });
  await page.goto(preview);

  const run = page.getByRole('button', { name: '运行仿真' });
  await page.keyboard.press('Tab');
  await expect(run).toBeFocused();
  await page.keyboard.press('Enter');

  await expect(page.getByText('仿真已收敛。')).toBeVisible();
  await expect(page.getByRole('table')).toHaveCount(2);
  const contentWidth = await page.evaluate(
    () => document.documentElement.scrollWidth,
  );
  expect(contentWidth).toBeLessThanOrEqual(width);
});
