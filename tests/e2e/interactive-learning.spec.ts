import { readFileSync, readdirSync } from "node:fs";
import path from "node:path";
import { test, expect, type Page, type Locator } from "@playwright/test";
import { openPage } from "./support";
const route = "/lessons/deep-learning-backpropagation-and-chain-rule";
async function edit(page: Page, cell: Locator, code: string) {
  const open = cell.getByRole("button", { name: "Edit code", exact: true });
  if (await open.count()) await open.click();
  await expect(cell.locator(".monaco-editor")).toBeVisible({ timeout: 30000 });
  const input = cell.getByRole("textbox", { name: /Editable source/ });
  await input.focus();
  await page.context().grantPermissions(["clipboard-read", "clipboard-write"]);
  await page.evaluate((text) => navigator.clipboard.writeText(text), code);
  // Permission changes can move focus. Refocus after writing the clipboard,
  // then use a real paste so Monaco preserves the authored indentation.
  await input.focus();
  await page.keyboard.press("Control+a");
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
  await page.keyboard.press("Control+Enter");
  await expect(cell.getByRole("log")).toContainText("Changed output: 9");
  await cell.getByRole("button", { name: "Reset code" }).click();
  await expect(cell.locator(".monaco-editor")).toContainText("import math");
  const sidecar = JSON.parse(
    readFileSync(
      path.join(
        process.env.CURRICULUM_TEST_ROOT || process.cwd(),
        "content/curriculum/interactions/deep-learning-backpropagation-and-chain-rule.json",
      ),
      "utf8",
    ),
  );
  const walk = sidecar.blocks.find(
    (block: { kind: string; fenceIndex?: number }) =>
      block.kind === "codeWalkthrough" && block.fenceIndex === 0,
  );
  const walkthrough = cell.getByRole("region", { name: walk.title });
  await expect(
    walkthrough.locator('[data-highlighted="true"]').first(),
  ).toContainText("import math");
  await walkthrough.getByRole("button", { name: "Next explanation" }).click();
  const originalSource = readFileSync(
    path.join(
      process.env.CURRICULUM_TEST_ROOT || process.cwd(),
      "content/curriculum/lessons/deep-learning/deep-learning-backpropagation-and-chain-rule.mdx",
    ),
    "utf8",
  );
  const firstCode = /```python\n([\s\S]*?)\n```/.exec(originalSource)![1];
  const nextStep = walk.steps[1];
  const expectedLine = firstCode
    .split("\n")
    .slice(nextStep.lineStart - 1, nextStep.lineEnd)
    .find((line) => line.trim())!;
  await expect(
    walkthrough
      .locator('[data-highlighted="true"]')
      .filter({ hasText: expectedLine })
      .first(),
  ).toBeVisible();
  const derivation = sidecar.blocks.find(
    (block: { kind: string }) => block.kind === "derivation",
  );
  const math = page.getByRole("region", { name: derivation.title });
  await expect(math).toContainText(`Step 1 of ${derivation.steps.length}`);
  await math.getByRole("button", { name: "Next step", exact: true }).click();
  await expect(math).toContainText(`Step 2 of ${derivation.steps.length}`);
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
  const banks = path.join(
    process.env.CURRICULUM_TEST_ROOT || process.cwd(),
    "content/curriculum/quizzes",
  );
  const registeredQuestions = readdirSync(banks)
    .filter((file) => file.endsWith(".json"))
    .flatMap((file) => {
      const data = JSON.parse(readFileSync(path.join(banks, file), "utf8"));
      return Array.isArray(data) ? data : [];
    });
  const actualQuestion = registeredQuestions.find(
    (question) => question.id === "backprop-quiz",
  );
  expect(actualQuestion).toBeDefined();
  await quiz.getByRole("radio").nth(actualQuestion.correctOption).check();
  await quiz.getByRole("button", { name: "Check answer" }).click();
  await expect(quiz.getByRole("status")).toContainText("Correct.");
  const challenge = page.locator('[data-question-id="backprop-coding"]'),
    editor = challenge.locator(".inline-playground");
  await edit(
    page,
    editor,
    registeredQuestions.find((question) => question.id === "backprop-coding")
      .answer,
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
  for (const [view, result] of [
    ["1", "mean_value"],
    ["2", "Alpha"],
  ] as const) {
    await page.getByLabel("View: 0 rows, 1 group means, 2 join").fill(view);
    await sql.getByRole("button", { name: "Run SQL", exact: true }).click();
    await expect(sql.getByRole("log")).toContainText(result, {
      timeout: 150000,
    });
  }
  const cell = page
    .locator(".inline-playground")
    .filter({
      has: page.getByRole("button", { name: "Run Python", exact: true }),
    })
    .first();
  await edit(page, cell, "import torch\nprint(torch.cuda.is_available())");
  await expect(
    cell.getByRole("button", { name: "Run Python", exact: true }),
  ).toBeDisabled();
  await expect(cell).toContainText("native ML framework or accelerator");
});
test("math and editors stay within mobile viewport in both themes", async ({
  page,
}, testInfo) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await openPage(page, route);
  const derivation = page.locator(".math-derivation").first();
  await derivation.getByRole("button", { name: "Show all steps" }).click();
  await expect(
    page.getByRole("navigation", { name: "Learning stages" }),
  ).toBeVisible();
  await expect(
    page
      .getByRole("navigation", { name: "Learning stages" })
      .getByRole("link", { name: "Experiments", exact: true }),
  ).toHaveAttribute("href", "#embedded-learning");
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
  await derivation.scrollIntoViewIfNeeded();
  await page.screenshot({
    path: testInfo.outputPath("interactive-math-dark-mobile.png"),
  });
});
test("registered teaching models expose working controls and render without browser errors", async ({
  page,
}) => {
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await openPage(page, "/lessons/python-variables");
  const selector = page.getByLabel("Registered experiment");
  await selector.selectOption("activation-functions");
  await page
    .getByLabel("Activation: 0 sigmoid, 1 ReLU, 2 tanh, 3 softplus")
    .fill("1");
  await expect(
    page.locator(
      '.registered-experiment[data-preset="activation-functions"] .calculation-results',
    ),
  ).toContainText("ReLU");
  await selector.selectOption("learning-rate");
  await expect(
    page.locator(
      '.registered-experiment[data-preset="learning-rate"] .calculation-results',
    ),
  ).toContainText("Learning rate: 0.100");
  const ids = await selector
    .locator("option")
    .evaluateAll((options) =>
      options.map((o) => (o as HTMLOptionElement).value),
    );
  for (const id of ids) {
    await selector.selectOption(id);
    await expect(
      page.locator(`.registered-experiment[data-preset="${id}"]`).last(),
    ).toHaveAttribute("data-preset", id);
    if (!["single-neuron", "sql-operations"].includes(id))
      await expect(
        page
          .locator(
            `.registered-experiment[data-preset="${id}"] .js-plotly-plot`,
          )
          .last(),
      ).toBeVisible({
        timeout: 30000,
      });
  }
  expect(errors).toEqual([]);
});
test("authored assessment browser selects real curriculum question IDs", async ({
  page,
}) => {
  await openPage(page, "/assessments");
  await page
    .getByLabel("Assessment lesson")
    .selectOption("deep-learning-backpropagation-and-chain-rule");
  const quiz = page.locator('[data-question-id="backprop-quiz"]');
  const bankRoot = path.join(
    process.env.CURRICULUM_TEST_ROOT || process.cwd(),
    "content/curriculum/quizzes",
  );
  const question = readdirSync(bankRoot)
    .filter((f) => f.endsWith(".json"))
    .flatMap((f) => {
      const data = JSON.parse(readFileSync(path.join(bankRoot, f), "utf8"));
      return Array.isArray(data) ? data : [];
    })
    .find((q) => q.id === "backprop-quiz");
  expect(question).toBeDefined();
  await quiz.getByRole("radio").nth(question.correctOption).check();
  await quiz.getByRole("button", { name: "Check answer" }).click();
  await expect(quiz.getByRole("status")).toContainText("Correct.");
  await page.getByLabel("Assessment lesson").selectOption("python-variables");
  await expect(
    page.locator('[data-question-id="python-variables-quiz"]'),
  ).toBeVisible();
  await expect(page.locator('[data-question-id="backprop-quiz"]')).toHaveCount(
    0,
  );
});
