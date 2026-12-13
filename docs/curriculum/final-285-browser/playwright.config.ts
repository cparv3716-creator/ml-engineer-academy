import {defineConfig, devices} from "@playwright/test";
export default defineConfig({
  testDir: "../../../tests/e2e",
  testMatch: "interactive-learning.spec.ts",
  timeout: 180000,
  expect: {timeout:15000},
  fullyParallel: false,
  workers:1,
  retries:0,
  reporter:"list",
  outputDir:"./test-results",
  use:{...devices["Desktop Chrome"],baseURL:"http://127.0.0.1:3229",trace:"retain-on-failure"},
});
