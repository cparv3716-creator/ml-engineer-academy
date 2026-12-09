import { test, expect } from "@playwright/test";
import { openPage } from "./support";
import { readFileSync } from "node:fs";
import type { Manifest } from "../../src/lib/curriculum-types";
const curriculum = JSON.parse(
  readFileSync("content/curriculum/manifest.json", "utf8"),
) as Manifest;
const allLessons = curriculum.tracks.flatMap((t) =>
  t.modules.flatMap((m) => m.lessons),
);
test("complete roadmap shows every module with published links only", async ({
  page,
}) => {
  await openPage(page, "/roadmap");
  await expect(page.locator("[data-module-id]")).toHaveCount(54);
  await expect(page.locator(".track-group")).toHaveCount(18);
  await expect(page.locator("a.lesson-row")).toHaveCount(
    allLessons.filter((l) => l.status === "published").length,
  );
  await expect(page.locator("div.lesson-row")).toHaveCount(
    allLessons.filter((l) => l.status === "planned").length,
  );
  await openPage(page, "/academy");
  await expect(page.locator("a.content-card")).toHaveCount(18);
  const planned = allLessons.find((l) => l.status === "planned")!;
  const response = await page.goto("/lessons/" + planned.slug);
  expect(response?.status()).toBe(404);
  await expect(
    page.getByRole("button", { name: "Mark as complete" }),
  ).toHaveCount(0);
});
test("actual MDX renders code, math and interactive regression", async ({
  page,
}) => {
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await openPage(page, "/lessons/python-variables");
  await expect(page.locator(".lesson-article > .prose").first()).toContainText(
    "Variables",
  );
  await expect(
    page.getByRole("button", { name: "Copy code" }).first(),
  ).toBeVisible();
  await openPage(page, "/lessons/supervised-simple-linear-regression");
  await expect(page.locator(".katex").first()).toBeVisible();
  await expect(
    page.getByRole("heading", { name: "Interactive companion" }),
  ).toBeVisible();
  expect(errors).toEqual([]);
});
test("server execution requires identity and never submits an unauthenticated job", async ({
  page,
}) => {
  let submissions = 0;
  page.on("request", (r) => {
    if (r.url().includes("/api/v1/code/run")) submissions++;
  });
  await openPage(page, "/studio");
  await page.getByRole("tab", { name: "C++", exact: true }).click();
  await page.getByRole("button", { name: "Run code", exact: true }).click();
  await expect(page.getByRole("log")).toContainText("Authentication required");
  await page.getByRole("tab", { name: "Java", exact: true }).click();
  await page.getByRole("button", { name: "Run code", exact: true }).click();
  await expect(page.getByRole("log")).toContainText("Authentication required");
  await page.getByRole("tab", { name: "Python", exact: true }).click();
  await page.getByLabel("Python execution provider").selectOption("server");
  await page.getByRole("button", { name: "Run code", exact: true }).click();
  await expect(page.getByRole("log")).toContainText("Authentication required");
  expect(submissions).toBe(0);
});
