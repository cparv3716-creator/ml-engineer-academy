// @vitest-environment node
import { it, expect } from "vitest";
import { readFileSync } from "node:fs";
import { parseTrustedLesson } from "@/lib/lesson-content.server";
import { validateInteractions } from "@/lib/interactive-contract";
import { normalizeDisplayMath } from "@/lib/markdown-math";
const original = (name: string) =>
  readFileSync(
    new URL(
      "./fixtures/lesson-blockers/" + name.split("/").at(-1),
      import.meta.url,
    ),
    "utf8",
  );

it("extracts all original Linear Regression fences before resolving walkthroughs", () => {
  const id = "supervised-simple-linear-regression";
  const lesson = parseTrustedLesson(
    original("lessons/supervised/" + id + ".mdx"),
    id,
  );
  expect(lesson.fences).toHaveLength(4);
  expect(lesson.fences?.map((f) => f.index)).toEqual([0, 1, 2, 3]);
  const sidecar = JSON.parse(original("interactions/" + id + ".json"));
  expect(() => validateInteractions(sidecar, id, lesson.fences!)).not.toThrow();
});
it("protects transpose products without permitting explicit mailto or unsafe links", () => {
  const id = "mathematics-transpose-and-inverse";
  expect(() =>
    parseTrustedLesson(original("lessons/mathematics/" + id + ".mdx"), id),
  ).not.toThrow();
  const prefix = "---\nid: fixture\ntitle: Fixture\nstatus: published\n---\n";
  expect(() =>
    parseTrustedLesson(
      prefix + "B.T@A.T and [ordinary](https://example.org).",
      "fixture",
    ),
  ).not.toThrow();
  expect(() =>
    parseTrustedLesson(prefix + "[explicit](mailto:B.T@A.T)", "fixture"),
  ).toThrow(/URL/);
  expect(() =>
    parseTrustedLesson(prefix + "[unsafe](javascript:alert)", "fixture"),
  ).toThrow(/URL/);
});
it("normalizes multiline equations without changing nested and read-only fences", () => {
  const source =
    "$$\\frac{\\alpha_1}{2}+\\beta\n=\\gamma$$\n\n```text\ndiagram\n```\n\n- nested:\n\n  ```python\n  print(2)\n  ```\n\n```dockerfile\nFROM python\n```";
  const normalized = normalizeDisplayMath(source).source;
  expect(normalized).toContain("$$\n\\frac");
  expect(normalized).toContain("=\\gamma\n$$");
  const parsed = parseTrustedLesson(
    "---\nid: fixture\ntitle: Fixture\nstatus: published\n---\n" + source,
    "fixture",
  );
  expect(parsed.fences?.map((f) => [f.index, f.language, f.source])).toEqual([
    [0, "text", "diagram"],
    [1, "python", "print(2)"],
    [2, "dockerfile", "FROM python"],
  ]);
});
