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
      result = line
        .replace(/^\s*\$\$(?=\S)/, () => "$$\n")
        .replace(/(?<=\S)\$\$\s*$/, () => "\n$$");
      if (result !== line) {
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

/** GFM mistakes bare Python transpose products for email addresses.
 * Only undo literal autolinks, never explicit links or math nodes.
 */
export function protectMatrixAutolinks() {
  return (tree: unknown, file: { value?: unknown }) => {
    type Node = {
      type: string;
      url?: string;
      value?: string;
      children?: Node[];
      position?: { start: { offset?: number }; end: { offset?: number } };
    };
    function visit(node: Node) {
      for (const child of node.children || []) {
        const text = child.children?.map((n) => n.value || "").join("") || "";
        const start = child.position?.start.offset,
          end = child.position?.end.offset;
        if (
          child.type === "link" &&
          child.url === "mailto:" + text &&
          /^[A-Za-z_]\w*\.T@[A-Za-z_]\w*\.T$/.test(text) &&
          start !== undefined &&
          end !== undefined &&
          String(file.value).slice(start, end) === text
        ) {
          child.type = "inlineCode";
          child.value = text;
          delete child.url;
          delete child.children;
        } else visit(child);
      }
    }
    visit(tree as Node);
  };
}
