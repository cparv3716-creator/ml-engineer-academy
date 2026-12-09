import type { CodeFence } from "./interactive-contract";
/** Expand compact display equations without changing code or original fence IDs. */
export function normalizeDisplayMath(source: string, fences: CodeFence[] = []) {
  let original = 0,
    delta = 0,
    marker = "",
    minimum = 0;
  const shifts: { at: number; delta: number }[] = [];
  const lines = source.split("\n").map((line) => {
    const fence = /^\s*(`{3,}|~{3,})/.exec(line);
    let result = line;
    if (fence) {
      const current = fence[1][0];
      if (!marker) {
        marker = current;
        minimum = fence[1].length;
      } else if (current === marker && fence[1].length >= minimum) marker = "";
    } else if (!marker) {
      const compact = /^\s*\$\$(.+)\$\$\s*$/.exec(line);
      if (compact) {
        result = "$$\n" + compact[1] + "\n$$";
        delta += result.length - line.length;
        shifts.push({ at: original + line.length, delta });
      }
    }
    original += line.length + 1;
    return result;
  });
  return {
    source: lines.join("\n"),
    fences: fences.map((f) => ({
      ...f,
      offset:
        f.offset + (shifts.filter((s) => s.at < f.offset).at(-1)?.delta || 0),
    })),
  };
}
