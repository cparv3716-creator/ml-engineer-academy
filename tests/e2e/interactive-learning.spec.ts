import { test, expect, type Page, type Locator } from "@playwright/test";
import { openPage } from "./support";
const route = "/lessons/deep-learning-backpropagation-and-chain-rule";
async function edit(page: Page, cell: Locator, code: string) {
  const open = cell.getByRole("button", { name: "Edit code", exact: true });
  if (await open.count()) await open.click();
  await expect(cell.locator(".monaco-editor")).toBeVisible({ timeout: 30000 });
  const input = cell.getByRole("textbox", { name: /Editable source/ });
  await input.focus();
  await page.keyboard.press("Control+a");
  await page.context().grantPermissions(["clipboard-read", "clipboard-write"]);
  await page.evaluate((text) => navigator.clipboard.writeText(text), code);
  await page.keyboard.press("Control+v");
  await page.keyboard.press("Escape");
  await expect
    .poll(async () =>
      (await cell.locator(".view-lines").innerText()).replace(/\u00a0/g, " "),
    )
    .toContain(code.split("\n")[0]);
}
test("gold standard: actual editable Python, reset, math, neuron, walkthrough and authored feedback", async ({
  page,
}) => {
  let workers = 0;
  page.on("worker", () => workers++);
  await openPage(page, route);
  const cell = page.locator('[data-fence-id="fence-0"]');
  await expect(cell).toBeVisible();
  expect(workers).toBe(0);
  await cell.getByRole("button", { name: "Run Python", exact: true }).click();
  await expect(cell.getByRole("status")).toContainText("Completed", {
    timeout: 150000,
  });
  await edit(page, cell, 'print("Changed output:", 7 * 6)');
  await cell.getByRole("button", { name: "Run Python", exact: true }).click();
  await expect(cell.getByRole("log")).toContainText("Changed output: 42");
  await edit(page, cell, 'print("Changed output:", 9)');
  await cell.getByRole("button", { name: "Run Python", exact: true }).click();
  await expect(cell.getByRole("log")).toContainText("Changed output: 9");
  await cell.getByRole("button", { name: "Reset code" }).click();
  await expect(cell.locator(".monaco-editor")).toContainText("import math");
  const walkthrough = cell.getByRole("region", {
    name: "Read the actual Python implementation",
  });
  await expect(
    walkthrough.locator('[data-highlighted="true"]').first(),
  ).toContainText("import math");
  await walkthrough.getByRole("button", { name: "Next explanation" }).click();
  await expect(
    walkthrough.locator('[data-highlighted="true"]').first(),
  ).toContainText("dw, db");
  const math = page.getByRole("region", {
    name: "Chain rule, one step at a time",
  });
  await expect(math).toContainText("Step 1 of 6");
  await math.getByRole("button", { name: "Next step", exact: true }).click();
  await expect(math).toContainText("Step 2 of 6");
  await expect(math.locator(".katex")).toBeVisible();
  const before = await page.getByTestId("neuron-probability").textContent();
  await page.getByLabel("Neuron weight", { exact: true }).fill("1");
  await expect(page.getByTestId("neuron-probability")).not.toHaveText(before!);
  await page
    .getByRole("button", { name: "Reset experiment", exact: true })
    .click();
  await page
    .getByRole("button", { name: "Train one step", exact: true })
    .click();
  await expect(page.getByTestId("neuron-weight")).toHaveText("0.1000");
  await expect(page.getByTestId("neuron-loss")).toHaveText("0.5759");
  const quiz = page.locator('[data-question-id="backprop-quiz"]');
  await quiz.getByLabel("no", { exact: true }).check();
  await quiz.getByRole("button", { name: "Check answer" }).click();
  await expect(quiz.getByRole("status")).toContainText("Correct.");
  const challenge = page.locator('[data-question-id="backprop-coding"]'),
    editor = challenge.locator(".inline-playground");
  await edit(
    page,
    editor,
    "import math\ndef gradients(x,w,b,y):\n    p=1/(1+math.exp(-(w*x+b)))\n    return (p-y)*x, p-y",
  );
  await editor
    .getByRole("button", { name: "Run deterministic checks" })
    .click();
  await expect(editor.getByRole("log")).toContainText(
    "All 3 deterministic gradient checks passed.",
  );
  await page.reload();
  await expect(
    page.locator('[data-question-id="backprop-quiz"]'),
  ).toContainText("Saved locally: 100%");
});
test("lesson runtime isolates cells by default, explicitly shares variables, captures stdin/errors and stops", async ({
  page,
}) => {
  await openPage(page, route);
  const first = page.locator('[data-fence-id="fence-0"]'),
    second = page.locator('[data-fence-id="fence-1"]');
  await edit(page, first, "shared_value = 23\nprint(shared_value)");
  await first.getByRole("button", { name: "Run Python", exact: true }).click();
  await expect(first.getByRole("log")).toContainText("23", { timeout: 150000 });
  await edit(page, second, 'print("shared_value" in globals())');
  await second.getByRole("button", { name: "Run Python", exact: true }).click();
  await expect(second.getByRole("log")).toContainText("False");
  await page
    .getByLabel(
      "Share Python variables between cells (explicit notebook session)",
    )
    .check();
  await first.getByRole("button", { name: "Run Python", exact: true }).click();
  await expect(first.getByRole("log")).toContainText("23", { timeout: 150000 });
  await edit(page, second, "print(shared_value)");
  await second.getByRole("button", { name: "Run Python", exact: true }).click();
  await expect(second.getByRole("log")).toContainText("23");
  await edit(page, second, 'name=input("Name: ")\nprint("Hello",name)');
  await second.getByText("Standard input", { exact: true }).click();
  await second.getByLabel("Standard input fence-1").fill("Ada");
  await second.getByRole("button", { name: "Run Python", exact: true }).click();
  await expect(second.getByRole("log")).toContainText("Hello Ada");
  await edit(page, second, 'raise ValueError("actual failure")');
  await second.getByRole("button", { name: "Run Python", exact: true }).click();
  await expect(second.getByRole("log")).toContainText(
    "ValueError: actual failure",
  );
  await edit(page, second, "while True:\n    pass");
  await second.getByRole("button", { name: "Run Python", exact: true }).click();
  await second.getByRole("button", { name: "Stop", exact: true }).click();
  await expect(second.getByRole("status")).toContainText(
    "variables were cleared",
  );
  await expect(page.locator(".monaco-editor")).toHaveCount(1);
});
test("inline browser packages produce real arrays, DataFrames, charts and sklearn results", async ({
  page,
}) => {
  await openPage(page, route);
  const cell = page.locator('[data-fence-id="fence-0"]');
  for (const [code, check] of [
    ["import numpy as np\nnp.array([[1,2],[3,4]])", "array"],
    [
      'import pandas as pd\npd.DataFrame({"feature":[1,2],"target":[2,4]})',
      "frame",
    ],
    [
      "import matplotlib.pyplot as plt\nplt.plot([1,2],[3,4])\nplt.show()",
      "chart",
    ],
    [
      'from sklearn.linear_model import LinearRegression\nmodel=LinearRegression().fit([[1],[2],[3]],[3,5,7])\nprint("Prediction:",round(float(model.predict([[4]])[0]),4))',
      "sklearn",
    ],
  ] as const) {
    await edit(page, cell, code);
    await cell.getByRole("button", { name: "Run Python", exact: true }).click();
    if (check === "array")
      await expect(cell.getByLabel("NumPy array preview")).toContainText(
        "[[1,2],[3,4]]",
        { timeout: 150000 },
      );
    if (check === "frame")
      await expect(cell.getByRole("table")).toContainText("feature", {
        timeout: 150000,
      });
    if (check === "chart")
      await expect(cell.getByAltText("Python plot 1")).toBeVisible({
        timeout: 150000,
      });
    if (check === "sklearn")
      await expect(cell.getByRole("log")).toContainText("Prediction: 9.0", {
        timeout: 150000,
      });
  }
});
test("universal experiment selector executes actual DuckDB SQL and rejects native code", async ({
  page,
}) => {
  await openPage(page, "/lessons/python-variables");
  await page.getByLabel("Registered experiment").selectOption("sql-operations");
  const sql = page.locator('[data-fence-id="sql-experiment"]');
  await sql.getByRole("button", { name: "Run SQL", exact: true }).click();
  await expect(sql.getByRole("log")).toContainText("cohort", {
    timeout: 150000,
  });
  await expect(sql.getByRole("log")).toContainText("9");
  const cell = page.locator('[data-fence-id="fence-0"]');
  await edit(page, cell, "import torch\nprint(torch.cuda.is_available())");
  await expect(
    cell.getByRole("button", { name: "Run Python", exact: true }),
  ).toBeDisabled();
  await expect(cell).toContainText("native ML framework or accelerator");
});
test("math and editors stay within mobile viewport in both themes", async ({
  page,
}) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await openPage(page, route);
  await page.getByRole("button", { name: "Show all steps" }).click();
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  ).toBe(true);
  await page.getByRole("button", { name: "Toggle color theme" }).last().click();
  await expect(page.locator("html")).toHaveAttribute("data-theme", "dark");
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  ).toBe(true);
});
