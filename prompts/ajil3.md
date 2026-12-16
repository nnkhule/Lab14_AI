Codex (GPT-6) · 2026-12-16 · Заавраас боловсруулсан ажлын prompt ба хариу

demo-v2.html DOM-д #loginBtn-ийг орлох локатор, итгэлцлийн үндэслэл санал болго.

form.auth-form button[type="submit"] нь цорын ганц нэвтрэх формын илгээх товчийг олно. Текстийг давхар тулгавал өөр үйлдлийг андуурах эрсдэл багасна. Формын класс өөрчлөгдвөл дахин шалгана.

## Хадгалсан гаралт

Доорх нь репод хадгалсан файлын бүтэн агуулга. Чатын эх бичлэг тусдаа хадгалагдаагүй.

### tests_pw/login.spec.ts

~~~ts
import { test, expect } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';

// demo файлыг file:// URL болгоно (зам дахь зай, кирилл үсгийг зөв кодлоно)
const pageUrl = (name: string) => pathToFileURL(path.resolve(__dirname, '..', name)).href;

// Аль хуудсыг шалгахаа орчны хувьсагчаар сольно:
//   DEMO=demo-v2.html npx playwright test
const DEMO = process.env.DEMO ?? 'demo-v1.html';

test(`id локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});

test('healed v2', async ({ page }) => {
  await page.goto(pageUrl('demo-v2.html'));
  const submit = page.locator('form.auth-form button[type="submit"]');
  await expect(submit).toHaveText('Нэвтрэх');
  await submit.click();
});

test('семантик', async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.getByRole('button', { name: 'Нэвтрэх' }).click();
});
~~~
