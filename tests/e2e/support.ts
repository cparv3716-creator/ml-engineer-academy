import { expect, type Page } from "@playwright/test";
// Static markup can arrive before React attaches event handlers.
export async function openPage(page: Page, path: string) {
  await page.goto(path);
  await expect(
    page.getByRole("button", { name: "Search academy" }),
  ).toBeEnabled();
}
