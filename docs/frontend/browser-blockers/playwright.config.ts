import { defineConfig } from "@playwright/test";
export default defineConfig({
  testDir: "../../../tests/e2e",
  timeout: 180000,
  expect: { timeout: 20000 },
  workers: 1,
  retries: 0,
  use: { baseURL: "http://127.0.0.1:3217", headless: true },
  reporter: "list",
});
