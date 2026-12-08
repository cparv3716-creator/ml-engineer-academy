import { openPage } from "./support";
import { test, expect } from "@playwright/test";
import { readFile } from "node:fs/promises";
test("cleaned CSV export preserves negative numeric values", async ({
  page,
}) => {
  await openPage(page, "/datasets");
  await page
    .getByLabel("Upload CSV dataset")
    .setInputFiles({
      name: "negative.csv",
      mimeType: "text/csv",
      buffer: Buffer.from("x,y\n-2,4\n3,9"),
    });
  const downloaded = page.waitForEvent("download");
  await page.getByRole("button", { name: "Export cleaned CSV" }).click();
  const file = await downloaded;
  expect(file.suggestedFilename()).toBe("cleaned-negative.csv");
  const csv = await readFile((await file.path())!, "utf8");
  expect(csv).toContain("-2,4");
  expect(csv).not.toContain("'-2");
});
test("key experiences fit mobile, tablet and desktop", async ({
  page,
}, testInfo) => {
  for (const width of [390, 768, 1440]) {
    await page.setViewportSize({ width, height: 900 });
    for (const route of [
      "/dashboard",
      "/lessons/linear-regression",
      "/studio",
      "/datasets",
      "/visualizations",
    ]) {
      await openPage(page, route);
      await page.addStyleTag({
        content:
          "*,*::before,*::after{transition:none!important;animation:none!important}",
      });
      expect(
        await page.evaluate(
          () => document.documentElement.scrollWidth <= innerWidth,
        ),
        `${route} at ${width}px`,
      ).toBe(true);
      if (route === "/dashboard" && width !== 768)
        await page.screenshot({
          path: testInfo.outputPath(`dashboard-${width}.png`),
          fullPage: true,
        });
    }
  }
});
