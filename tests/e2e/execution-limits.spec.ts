import { openPage } from "./support";
import { test, expect } from "@playwright/test";
test("Python stop terminates a worker and reports cleared state", async ({
  page,
}) => {
  await openPage(page, "/notebook");
  await page.getByLabel("Cell 2 source").fill("while True:\n    pass");
  await page
    .locator(".cell")
    .nth(1)
    .getByRole("button", { name: "Run cell", exact: true })
    .click();
  await page.getByRole("button", { name: "Stop", exact: true }).click();
  await expect(page.getByRole("status")).toContainText(
    "variables were cleared",
  );
  await expect(
    page.getByRole("button", { name: "Run all", exact: true }),
  ).toBeEnabled();
});
test("remote languages show provider errors instead of invented output", async ({
  page,
}) => {
  await openPage(page, "/studio");
  await page.getByRole("tab", { name: "C++", exact: true }).click();
  await page.getByRole("button", { name: "Run code", exact: true }).click();
  await expect(page.getByRole("log")).toContainText(
    "Execution service unavailable",
  );
});
