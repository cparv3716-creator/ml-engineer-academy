import { describe, it, expect } from "vitest";
import { adaptManifest, manifest } from "@/lib/curriculum";
import {
  parseCsv,
  columnStats,
  duplicateCount,
  correlation,
  exportCsv,
} from "@/lib/dataset";
import { parseProgress, emptyProgress, streak } from "@/lib/progress";
import { labNames, computeLab, softmax, entropy, mse } from "@/lib/labs";
describe("curriculum boundary", () => {
  it("accepts the integration contract", () =>
    expect(adaptManifest(manifest).tracks).toHaveLength(18));
  it("rejects malformed and duplicate lessons", () => {
    expect(() => adaptManifest({ schemaVersion: "2", tracks: [] })).toThrow();
    const duplicate = structuredClone(manifest);
    duplicate.tracks[0].modules[0].lessons.push(
      duplicate.tracks[0].modules[0].lessons[0],
    );
    expect(() => adaptManifest(duplicate)).toThrow();
  });
});
describe("dataset calculations", () => {
  const parsed = parseCsv("x,y,label\n1,2,A\n2,4,B\n2,4,B\n,6,C");
  it("parses quoted CSV safely", () =>
    expect(parseCsv('name,value\n"a,b",3').rows[0].name).toBe("a,b"));
  it("computes stats including missingness", () => {
    expect(columnStats(parsed.rows, "x")).toMatchObject({
      missing: 1,
      type: "Numerical",
      mean: 5 / 3,
    });
    expect(duplicateCount(parsed.rows, parsed.columns)).toBe(1);
    expect(correlation(parsed.rows, "x", "y")).toBeCloseTo(1);
  });
  it("handles constant correlations", () =>
    expect(
      correlation(
        [
          { x: "1", y: "2" },
          { x: "1", y: "3" },
        ],
        "x",
        "y",
      ),
    ).toBeNull());
  it("escapes spreadsheet formula payloads", () =>
    expect(exportCsv([{ a: "=1+2" }], ["a"])).toContain("'=1+2"));
  it("preserves negative numeric values when exporting", () =>
    expect(exportCsv([{ a: "-2.5" }], ["a"])).not.toContain("'-2.5"));
  it("rejects ragged CSV", () =>
    expect(() => parseCsv("a,b\n1,2,3")).toThrow());
  it("rejects duplicate headers instead of accepting automatic renaming", () =>
    expect(() => parseCsv("value,value\n1,2")).toThrow("unique"));
});
describe("progress integrity", () => {
  it("validates saved data", () => {
    expect(parseProgress(null)).toEqual(emptyProgress);
    expect(() => parseProgress("{broken")).toThrow();
    expect(() =>
      parseProgress(JSON.stringify({ ...emptyProgress, goal: -1 })),
    ).toThrow();
  });
  it("uses calendar days for streaks", () => {
    expect(
      streak(
        [
          { date: "2026-12-07", minutes: 30 },
          { date: "2026-12-06", minutes: 20 },
        ],
        new Date(2026, 11, 8),
      ),
    ).toBe(2);
    expect(
      streak([{ date: "2026-12-05", minutes: 20 }], new Date(2026, 11, 8)),
    ).toBe(0);
  });
});
describe("lab mathematics", () => {
  it("uses stable softmax", () => {
    const p = softmax([1000, 1001, 1002]);
    expect(p.reduce((a, b) => a + b, 0)).toBeCloseTo(1);
    expect(p[2]).toBeGreaterThan(p[0]);
  });
  it("calculates entropy and MSE", () => {
    expect(entropy(0.5)).toBe(1);
    expect(entropy(0)).toBe(0);
    expect(mse([1, 3], [2, 4])).toBe(1);
  });
  it.each(labNames)("%s calculates data at parameter boundaries", (name) => {
    for (const n of [-4, 0, 4]) {
      const r = computeLab(name, n, n);
      expect(r.data.length).toBeGreaterThan(0);
      expect(r.explanation.length).toBeGreaterThan(30);
      expect(r.metrics.join(" ")).not.toMatch(/NaN|Infinity/);
    }
  });
});
