import { openPage } from "./support";
import { test, expect } from "@playwright/test";
test("lesson completion, notes and bookmarks survive reload", async ({
  page,
}) => {
  await openPage(page, "/lessons/python-variables");
  await page
    .getByLabel("Personal lesson notes")
    .fill("Assignment labels an object.");
  await page.getByRole("button", { name: "Bookmark", exact: true }).click();
  await page.getByRole("button", { name: "Mark as complete" }).click();
  await page.reload();
  await expect(
    page.getByRole("button", { name: "Completed · undo" }),
  ).toBeVisible();
  await expect(page.getByLabel("Personal lesson notes")).toHaveValue(
    "Assignment labels an object.",
  );
  await openPage(page, "/dashboard");
  await expect(page.getByText("01", { exact: true })).toBeVisible();
});
test("global search supports keyboard navigation", async ({ page }) => {
  await openPage(page, "/dashboard");
  await page.keyboard.press("Control+k");
  await page.getByLabel("Search topics and lessons").fill("Variables");
  await page.keyboard.press("Enter");
  await expect(page).toHaveURL(/lessons\/python-variables/);
});
test("CSV explorer cleans and recalculates uploaded data", async ({ page }) => {
  await openPage(page, "/datasets");
  await page.getByLabel("Upload CSV dataset").setInputFiles({
    name: "sample.csv",
    mimeType: "text/csv",
    buffer: Buffer.from("x,y,label\n1,2,A\n2,4,B\n2,4,B\n,6,C"),
  });
  await expect(page.getByText("sample.csv", { exact: true })).toBeVisible();
  await page.getByLabel("Remove duplicates").check();
  await page.getByLabel("Drop rows with missing values").check();
  await expect(
    page.getByText("Showing 2 of 2 filtered rows.", { exact: false }),
  ).toBeVisible();
});
test("Python executes NumPy in a real browser worker", async ({ page }) => {
  await openPage(page, "/python-playground");
  await page.getByRole("button", { name: "Run code", exact: true }).click();
  await expect(page.getByRole("log")).toContainText("Mean: 3.0", {
    timeout: 150000,
  });
  await expect(page.getByRole("log")).toContainText(
    "Standard deviation: 1.414",
  );
});
test("DuckDB executes SQL locally", async ({ page }) => {
  await openPage(page, "/sql-playground");
  await page.getByRole("button", { name: "Run code", exact: true }).click();
  await expect(page.getByRole("log")).toContainText('"squared"', {
    timeout: 150000,
  });
  await expect(page.getByRole("log")).toContainText("25");
});
test("mobile navigation and theme work without overflow", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await openPage(page, "/dashboard");
  await page.getByRole("button", { name: "Open navigation" }).click();
  await page
    .getByRole("link", { name: "Dataset explorer", exact: true })
    .click();
  await expect(
    page.getByRole("heading", { name: "Dataset explorer", exact: true }),
  ).toBeVisible();
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  ).toBe(true);
  await page.getByRole("button", { name: "Toggle color theme" }).last().click();
  await expect(page.locator("html")).toHaveAttribute("data-theme", "dark");
});
test("tutor transparently reports missing integration", async ({ page }) => {
  await openPage(page, "/tutor");
  await page
    .getByLabel("Message for AI tutor")
    .fill("Explain gradient descent");
  await page.getByRole("button", { name: "Check tutor connection" }).click();
  await expect(
    page.getByRole("alert").filter({ hasText: "not connected yet" }),
  ).toBeVisible();
});
test("notebook shares variables, renders DataFrames, and saves source", async ({
  page,
}) => {
  await openPage(page, "/notebook");
  await page.getByRole("button", { name: "Run all", exact: true }).click();
  await expect(page.getByText("Mean: 3.0", { exact: true })).toBeVisible({
    timeout: 150000,
  });
  await page
    .getByRole("button", { name: "Add code cell", exact: true })
    .click();
  await page
    .getByLabel("Cell 4 source")
    .fill(
      'import pandas as pd\npd.DataFrame({"x": values, "squared": [x*x for x in values]})',
    );
  await page
    .locator(".cell")
    .nth(3)
    .getByRole("button", { name: "Run cell", exact: true })
    .click();
  await expect(page.getByRole("table")).toBeVisible({ timeout: 150000 });
  await expect(page.getByRole("table")).toContainText("squared");
  await page
    .getByRole("button", { name: "Save notebook", exact: true })
    .click();
  await page.reload();
  await expect(page.getByLabel("Cell 4 source")).toHaveValue(/pd.DataFrame/);
});
test("Matplotlib renders a real plot artifact", async ({ page }) => {
  await openPage(page, "/studio");
  await expect(page.locator(".monaco-editor")).toBeVisible({ timeout: 30000 });
  await page.getByLabel("Sample program").selectOption("2");
  await page.getByRole("button", { name: "Run code", exact: true }).click();
  await expect(page.getByAltText("Python plot 1")).toBeVisible({
    timeout: 150000,
  });
});
test("JavaScript and TypeScript samples execute in isolated workers", async ({
  page,
}) => {
  await openPage(page, "/studio");
  await page.getByRole("tab", { name: "JavaScript", exact: true }).click();
  await page.getByRole("button", { name: "Run code", exact: true }).click();
  await expect(page.getByRole("log")).toContainText("Mean: 3");
  await page.getByRole("tab", { name: "TypeScript", exact: true }).click();
  await page.getByRole("button", { name: "Run code", exact: true }).click();
  await expect(page.getByRole("log")).toContainText("49", { timeout: 30000 });
});
test("all lab calculations update charts without browser exceptions", async ({
  page,
}) => {
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await openPage(page, "/visualizations?lab=Sigmoid");
  await expect(
    page.getByRole("tab", { name: "Sigmoid", exact: true }),
  ).toHaveAttribute("aria-selected", "true");
  for (const tab of await page.getByRole("tab").all()) {
    await tab.click();
    await page.getByLabel("Parameter A").fill("2");
    await expect(page.locator(".js-plotly-plot")).toBeVisible({
      timeout: 30000,
    });
  }
  expect(errors).toEqual([]);
});
