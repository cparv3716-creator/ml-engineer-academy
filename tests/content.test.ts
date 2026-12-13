// @vitest-environment node
import { describe, it, expect, vi } from "vitest";
import path from "node:path";
import {
  manifest,
  lessons,
  allLessons,
  curriculumCounts,
  adaptManifest,
} from "@/lib/curriculum";
import {
  parseTrustedLesson,
  resolveLessonContent,
  isContained,
} from "@/lib/lesson-content.server";
import { emptyProgress, reconcileCurriculumProgress } from "@/lib/progress";
const source = (body: string) =>
  "---\nid: safe-lesson\ntitle: Safe lesson\nstatus: published\n---\n" + body;
describe("unified curriculum", () => {
  it("matches the full delivery without inventing planned content", () => {
    expect(curriculumCounts).toEqual({
      tracks: 18,
      modules: 54,
      total: 285,
      published: lessons.length,
      planned: allLessons.filter((l) => l.status === "planned").length,
    });
  });
  it.each(lessons.map((l) => [l.id]))(
    "resolves actual published MDX: %s",
    async (id) => {
      const content = await resolveLessonContent(id);
      expect(content?.blocks.length).toBeGreaterThan(0);
      expect(content?.sections.length).toBeGreaterThan(0);
    },
  );
  it("refuses planned IDs, filesystem paths and unknown IDs", async () => {
    for (const id of [
      ...allLessons.filter((l) => l.status === "planned").map(l => l.id),
      "../manifest.json",
      "C:\\secret",
      "lessons/python/python-variables.mdx",
      "unknown",
    ])
      expect(await resolveLessonContent(id)).toBeNull();
    const root = path.resolve("content/curriculum/lessons");
    expect(isContained(root, path.join(root, "python", "lesson.mdx"))).toBe(
      true,
    );
    expect(isContained(root, root + "-outside/lesson.mdx")).toBe(false);
    expect(isContained(root, path.resolve(root, "../secret"))).toBe(false);
  });
  it("refuses a planned ID with a real file using an isolated catalog fixture", async () => {
    const fixture = structuredClone(manifest);
    const pending = fixture.tracks[0].modules[0].lessons[0];
    pending.status = "planned";
    vi.resetModules();
    vi.doMock("../content/curriculum/manifest.json", () => ({ default: fixture }));
    try {
      const { resolveLessonContent: resolveFixture } = await import("@/lib/lesson-content.server");
      expect(await resolveFixture(pending.id)).toBeNull();
    } finally {
      vi.doUnmock("../content/curriculum/manifest.json");
      vi.resetModules();
    }
  });
  it.each(["unknown", "self", "cycle", "metadata", "duplicate-module", "path"])(
    "rejects invalid %s",
    (kind) => {
      const m = structuredClone(manifest),
        a = m.tracks[0].modules[0].lessons[0],
        b = m.tracks[0].modules[0].lessons[1];
      if (kind === "unknown") a.prerequisites = ["absent"];
      if (kind === "self") a.prerequisites = [a.id];
      if (kind === "cycle") {
        a.prerequisites = [b.id];
        b.prerequisites = [a.id];
      }
      if (kind === "metadata") a.estimatedMinutes = 0;
      if (kind === "duplicate-module")
        m.tracks[1].modules[0].id = m.tracks[0].modules[0].id;
      if (kind === "path") a.path = "../../secret.mdx";
      expect(() => adaptManifest(m)).toThrow();
    },
  );
});
describe("trusted MDX boundary", () => {
  it.each([
    'import X from "evil"',
    "export const value = 1",
    "{process.exit()}",
    "<script>alert(1)</script>",
    '<iframe src="https://evil.test" />',
    "<MiniRegression onClick={alert} />",
    "<MiniRegression {...props} />",
    "<MiniRegression>text</MiniRegression>",
    "[unsafe](javascript:alert%281%29)",
    "```ruby\nputs 1\n```",
  ])("refuses executable or unapproved content: %s", (body) =>
    expect(() => parseTrustedLesson(source(body), "safe-lesson")).toThrow(),
  );
  it("accepts Dockerfile fences as inert lesson content", () => {
    expect(() =>
      parseTrustedLesson(
        source("```dockerfile\nFROM python:3.12-slim\n```"),
        "safe-lesson",
      ),
    ).not.toThrow();
  });
  it("keeps math and code as data and maps only approved components", () => {
    const content = parseTrustedLesson(
      source(
        '## Math\n\n$$\\frac{x}{2}$$\n\n```python\nx = {"value": 1}\n```\n\n<MiniRegression />\n\n<LessonMediaBlock type="diagram" title="Flow" steps=\'["Input","Output"]\' />',
      ),
      "safe-lesson",
    );
    expect(content.sections).toEqual(["Math"]);
    expect(content.blocks.map((b) => b.type)).toEqual([
      "markdown",
      "MiniRegression",
      "LessonMediaBlock",
    ]);
  });
  it("rejects frontmatter mismatch and unsafe media", () => {
    expect(() => parseTrustedLesson(source("Hello"), "another-id")).toThrow();
    expect(() =>
      parseTrustedLesson(
        source(
          '<LessonMediaBlock type="image" src="javascript:alert(1)" alt="Image" />',
        ),
        "safe-lesson",
      ),
    ).toThrow();
    expect(() =>
      parseTrustedLesson(
        source(
          '<LessonMediaBlock type="video" src="https://evil.test/embed/video" title="Video" />',
        ),
        "safe-lesson",
      ),
    ).toThrow();
  });
});
it("preserves legacy notes and records while mapping regression to its actual ID", () => {
  const p = {
    ...structuredClone(emptyProgress),
    completed: ["linear-regression"],
    bookmarks: ["linear-regression"],
    notes: { "linear-regression": "Keep this" },
    revision: { "linear-regression": "2026-12-10" },
  };
  const result = reconcileCurriculumProgress(p);
  expect(result.completed).toEqual(["supervised-simple-linear-regression"]);
  expect(result.notes["supervised-simple-linear-regression"]).toBe("Keep this");
  expect(result.notes["linear-regression"]).toBe("Keep this");
  expect(p.completed).toEqual(["linear-regression"]);
});
