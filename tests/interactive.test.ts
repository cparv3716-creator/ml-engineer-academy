// @vitest-environment node
import { describe, it, expect, vi } from "vitest";
import {
  validateInteractions,
  experimentIds,
  existingExperimentMap,
  type ExperimentId,
} from "@/lib/interactive-contract";
import { parseTrustedLesson } from "@/lib/lesson-content.server";
import { backpropCompanion } from "@/lib/backprop-companion";
import { computeExperiment, controlsFor, neuron } from "@/lib/experiments";
import { computeLab, type LabName } from "@/lib/labs";
import { codeCompatibility } from "@/lib/code-compatibility";
import { readFile } from "node:fs/promises";
import * as fs from "node:fs/promises";
import path from "node:path";
import { lessons } from "@/lib/curriculum";
import { resolveInteractiveResources } from "@/lib/lesson-interactions.server";
import { normalizeDisplayMath } from "@/lib/markdown-math";
vi.mock("node:fs/promises", async (importOriginal) => {
  const actual = await importOriginal<typeof import("node:fs/promises")>();
  return { ...actual, realpath: vi.fn(actual.realpath) };
});
it("normalizes display math while preserving original fence references and code text", () => {
  const source = '$$x=2$$\n\n```python\nprint("$$keep$$")\n```';
  const offset = source.indexOf("```python");
  const r = normalizeDisplayMath(source, [
    { index: 4, language: "python", source: 'print("$$keep$$")', offset },
  ]);
  expect(r.source).toContain("$$\nx=2\n$$");
  expect(r.source).toContain('print("$$keep$$")');
  expect(r.fences[0].offset).toBe(r.source.indexOf("```python"));
  expect(r.fences[0].index).toBe(4);
});
describe("strict sidecar contract", () => {
  const fences = [
    { index: 0, language: "text", source: "diagram", offset: 0 },
    { index: 1, language: "python", source: "x=1\nprint(x)", offset: 25 },
  ];
  const valid = {
    schemaVersion: "1.0.0",
    lessonId: "python-variables",
    blocks: [
      {
        id: "walk",
        kind: "codeWalkthrough",
        title: "Walk",
        fenceIndex: 1,
        steps: [{ lineStart: 1, lineEnd: 2, explanation: "Bind and print." }],
      },
    ],
  };
  it("counts every fence in source order, including nested non-Python blocks", () => {
    const c = parseTrustedLesson(
      "---\nid: example\ntitle: Example\nstatus: published\n---\n```text\ndiagram\n```\n\n- Nested:\n\n  ```python\n  print(2)\n  ```",
      "example",
    );
    expect(c.fences?.map((f) => [f.index, f.language])).toEqual([
      [0, "text"],
      [1, "python"],
    ]);
    expect(c.blocks[0].type === "markdown" && c.blocks[0].fences?.length).toBe(
      2,
    );
  });
  it("validates the exact published Backpropagation fence lines", async () => {
    const source = await readFile(
      "content/curriculum/lessons/deep-learning/deep-learning-backpropagation-and-chain-rule.mdx",
      "utf8",
    );
    const content = parseTrustedLesson(source, backpropCompanion.lessonId);
    const sidecar = JSON.parse(
      await readFile(
        "content/curriculum/interactions/" +
          backpropCompanion.lessonId +
          ".json",
        "utf8",
      ),
    );
    expect(
      validateInteractions(
        sidecar,
        backpropCompanion.lessonId,
        content.fences!,
      ),
    ).toEqual(sidecar);
    const walks = sidecar.blocks.filter(
      (block: { kind: string }) => block.kind === "codeWalkthrough",
    );
    expect(walks.length).toBeGreaterThan(0);
    for (const walk of walks) {
      const fence = content.fences!.find((f) => f.index === walk.fenceIndex)!;
      for (const step of walk.steps) {
        expect(
          fence.source
            .split("\n")
            .slice(step.lineStart - 1, step.lineEnd)
            .join("\n")
            .trim(),
        ).not.toBe("");
      }
    }
  });
  it("accepts registered literal data", () =>
    expect(
      validateInteractions(valid, "python-variables", fences).blocks,
    ).toHaveLength(1));
  it.each([
    "version",
    "lesson",
    "unknown",
    "line",
    "fence",
    "duplicate",
    "preset",
    "choice",
    "expression",
  ])("rejects %s corruption", (kind) => {
    const v = structuredClone(valid) as unknown as Record<string, unknown>;
    const blocks = v.blocks as Record<string, unknown>[];
    if (kind === "version") v.schemaVersion = "2";
    if (kind === "lesson") v.lessonId = "../secret";
    if (kind === "unknown") v.import = "evil";
    if (kind === "line")
      blocks[0].steps = [{ lineStart: 1, lineEnd: 20, explanation: "outside" }];
    if (kind === "fence") blocks[0].fenceIndex = 99;
    if (kind === "duplicate") blocks.push({ ...blocks[0] });
    if (kind === "preset")
      v.blocks = [
        {
          id: "bad",
          kind: "experiment",
          title: "Bad",
          preset: "javascript:evil()",
          instructions: "bad",
        },
      ];
    if (kind === "choice")
      v.blocks = [
        {
          id: "bad",
          kind: "knowledgeCheck",
          prompt: "?",
          options: ["a", "b"],
          correctIndex: 2,
          explanation: "bad",
        },
      ];
    if (kind === "expression")
      blocks[0].steps = [
        { lineStart: 1, lineEnd: 2, explanation: { code: "process.exit()" } },
      ];
    expect(() => validateInteractions(v, "python-variables", fences)).toThrow();
  });
});
describe("experiment calculations", () => {
  it("evaluates activations, empty tokenization and a learning-rate adaptation", () => {
    expect(computeExperiment("activation-functions", 1, -2).metrics).toContain(
      "At x=0: 0.0000",
    );
    expect(computeExperiment("activation-functions", 2, 0).metrics).toContain(
      "At x=0: 0.0000",
    );
    expect(computeExperiment("tokenization", 0, 10, "   ").metrics).toContain(
      "Tokens: 0",
    );
    expect(computeExperiment("learning-rate", 0.1, 0)).toEqual(
      computeLab("Gradient descent", 20 * 0.1 - 4.1, 0),
    );
    expect(controlsFor("pca")[1].disabled).toBe(true);
    expect(controlsFor("decision-trees")[0].disabled).toBe(true);
  });
  it("computes and trains the worked sigmoid neuron correctly", () => {
    const g = neuron(2, 0, 0, 1);
    expect(g).toMatchObject({ p: 0.5, dw: -1, db: -0.5 });
    const after = neuron(2, -0.1 * g.dw, -0.1 * g.db, 1);
    expect(after.p).toBeCloseTo(0.5621765);
    expect(after.loss).toBeLessThan(g.loss);
    expect(Number.isFinite(neuron(4, 1000, 0, 0).loss)).toBe(true);
  });
  it.each(Object.entries(existingExperimentMap))(
    "reuses %s rather than duplicating calculations",
    (id, name) =>
      expect(computeExperiment(id as ExperimentId, 1, 0)).toEqual(
        computeLab(name as LabName, 1, 0),
      ),
  );
  it.each(
    experimentIds.filter(
      (id) =>
        ![
          "single-neuron",
          "sql-operations",
          ...Object.keys(existingExperimentMap),
        ].includes(id),
    ),
  )("%s computes at control boundaries", (id) => {
    const c = controlsFor(id as ExperimentId);
    for (const [a, b] of [
      [c[0].min, c[1].min],
      [c[0].initial, c[1].initial],
      [c[0].max, c[1].max],
    ]) {
      const r = computeExperiment(id as ExperimentId, a, b);
      expect(r.explanation.length).toBeGreaterThan(40);
      expect(r.metrics.join(" ")).not.toMatch(/NaN|Infinity/);
    }
  });
  it("broadcasts only compatible dimensions and validates chunk overlap", () => {
    expect(computeExperiment("numpy-broadcasting", 3, 2).data).toEqual([]);
    expect(computeExperiment("chunking", 4, 5).metrics).toEqual([
      "Overlap must be smaller than chunk size",
    ]);
  });
});
describe("execution capability classification", () => {
  it.each([
    "import numpy as np\nnp.array([1,2])",
    'import pandas as pd\npd.DataFrame({"x":[1]})',
    "import matplotlib.pyplot as plt\nplt.plot([1,2])",
    "from sklearn.linear_model import LinearRegression",
  ])("permits real browser attempts", (code) =>
    expect(codeCompatibility("python", code).runnable).toBe(true),
  );
  it.each([
    "import torch",
    "import tensorflow",
    "import subprocess",
    "from pathlib import Path",
    'open("private.csv")',
    'pd.read_csv("datasets/source.csv")',
    'requests.get("https://api.example.test")',
  ])("labels native/service requirements", (code) =>
    expect(codeCompatibility("python", code).runnable).toBe(false),
  );
  it("permits standalone SQL while never inventing required tables", () =>
    expect(
      codeCompatibility("sql", "SELECT * FROM missing_table").runnable,
    ).toBe(true));
});

// The frontend fallback was authored against this original seven-line fixture.
// The published lesson now has a richer implementation and its own sidecar.
const companionFixture = [
  "import math",
  "x, w, b, y = 2., 0., 0., 1.",
  "p = 1 / (1+math.exp(-(w*x+b)))",
  "dw, db = (p-y)*x, p-y",
  "assert (p,dw,db) == (0.5,-1.,-0.5)",
  "w, b = w-0.1*dw, b-0.1*db",
  "assert abs((w*x+b)-0.25) < 1e-12",
].join("\n");
const companionFences = [
  { index: 0, language: "python", source: companionFixture, offset: 0 },
];

describe("frontend companion and curriculum precedence", () => {
  it("validates the original companion against its exact implementation", () => {
    expect(
      validateInteractions(
        backpropCompanion,
        backpropCompanion.lessonId,
        companionFences,
      ),
    ).toEqual(backpropCompanion);
    expect(companionFences[0].source.split("\n")[5]).toMatch(/w, b =/);
  });
  it("uses the actual curriculum sidecar ahead of the frontend companion", async () => {
    const source = await readFile(
      "content/curriculum/lessons/deep-learning/deep-learning-backpropagation-and-chain-rule.mdx",
      "utf8",
    );
    const content = parseTrustedLesson(source, backpropCompanion.lessonId);
    const sidecar = JSON.parse(
      await readFile(
        "content/curriculum/interactions/" +
          backpropCompanion.lessonId +
          ".json",
        "utf8",
      ),
    );
    const result = await resolveInteractiveResources(
      backpropCompanion.lessonId,
      content.fences!,
    );
    expect(result.interactionSource).toBe("curriculum");
    expect(result.interactions).toEqual(sidecar);
  });
  it("falls back only when the sidecar is absent, without editing curriculum files", async () => {
    const original = (
      await vi.importActual<typeof import("node:fs/promises")>(
        "node:fs/promises",
      )
    ).realpath;
    const missing = path.resolve(
      "content/curriculum/interactions",
      backpropCompanion.lessonId + ".json",
    );
    const spy = vi.mocked(fs.realpath).mockImplementation(async (...args) => {
      if (String(args[0]) === missing)
        throw Object.assign(new Error("fixture absent"), { code: "ENOENT" });
      return original(...args);
    });
    try {
      const result = await resolveInteractiveResources(
        backpropCompanion.lessonId,
        companionFences,
      );
      expect(result.interactionSource).toBe("frontend-companion");
      expect(result.interactions).toEqual(backpropCompanion);
    } finally {
      spy.mockImplementation(original);
    }
  });
  it("never masks invalid sidecar ranges with the fallback", async () => {
    await expect(
      resolveInteractiveResources(backpropCompanion.lessonId, []),
    ).rejects.toThrow();
  });
});

it.each(lessons)(
  "validates $id sidecar against original fences and nonempty highlighted ranges",
  async (lesson) => {
    const source = await readFile(
      path.join("content/curriculum", lesson.path),
      "utf8",
    );
    const content = parseTrustedLesson(source, lesson.id);
    const sidecar = JSON.parse(
      await readFile(
        path.join("content/curriculum/interactions", lesson.id + ".json"),
        "utf8",
      ),
    );
    const validated = validateInteractions(sidecar, lesson.id, content.fences!);
    for (const walk of validated.blocks) {
      if (walk.kind !== "codeWalkthrough") continue;
      const fence = content.fences!.find((f) => f.index === walk.fenceIndex);
      expect(fence, lesson.id + ": " + walk.id).toBeDefined();
      for (const step of walk.steps) {
        expect(
          fence!.source
            .split("\n")
            .slice(step.lineStart - 1, step.lineEnd)
            .join("\n")
            .trim(),
          lesson.id + ": " + walk.id,
        ).not.toBe("");
      }
    }
  },
);
