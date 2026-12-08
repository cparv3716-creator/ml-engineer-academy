import Papa from "papaparse";
export type Row = Record<string, string>;
export function parseCsv(text: string): { rows: Row[]; columns: string[] } {
  const result = Papa.parse<Row>(text, {
    header: true,
    skipEmptyLines: "greedy",
    transformHeader: (h) => h.trim(),
  });
  if (result.errors.length) throw new Error(result.errors[0].message);
  if (Object.keys(result.meta.renamedHeaders || {}).length)
    throw new Error("CSV needs unique, nonempty column headers.");
  const columns = result.meta.fields || [];
  if (
    !columns.length ||
    columns.some((c) => !c) ||
    new Set(columns).size !== columns.length
  )
    throw new Error("CSV needs unique, nonempty column headers.");
  if (result.data.length > 50000)
    throw new Error("This preview supports up to 50,000 rows.");
  return { rows: result.data, columns };
}
export function numeric(v: string | undefined) {
  return v !== undefined && v.trim() !== "" && Number.isFinite(Number(v));
}
export function columnStats(rows: Row[], column: string) {
  const filled = rows
    .map((r) => r[column] || "")
    .filter((v) => v.trim() !== "");
  const isNumeric = filled.length > 0 && filled.every(numeric);
  const values = isNumeric ? filled.map(Number) : [];
  const mean = values.length
    ? values.reduce((a, b) => a + b, 0) / values.length
    : null;
  return {
    type: isNumeric ? "Numerical" : "Categorical",
    missing: rows.length - filled.length,
    unique: new Set(filled).size,
    mean,
    min: values.length ? Math.min(...values) : null,
    max: values.length ? Math.max(...values) : null,
    values,
  };
}
export function duplicateCount(rows: Row[], columns: string[]) {
  return (
    rows.length -
    new Set(rows.map((r) => JSON.stringify(columns.map((c) => r[c] || ""))))
      .size
  );
}
export function correlation(rows: Row[], a: string, b: string): number | null {
  const pairs = rows
    .filter((r) => numeric(r[a]) && numeric(r[b]))
    .map((r) => [Number(r[a]), Number(r[b])]);
  if (pairs.length < 2) return null;
  const mx = pairs.reduce((n, p) => n + p[0], 0) / pairs.length,
    my = pairs.reduce((n, p) => n + p[1], 0) / pairs.length;
  const denom = Math.sqrt(
    pairs.reduce((n, p) => n + (p[0] - mx) ** 2, 0) *
      pairs.reduce((n, p) => n + (p[1] - my) ** 2, 0),
  );
  return denom
    ? pairs.reduce((n, p) => n + (p[0] - mx) * (p[1] - my), 0) / denom
    : null;
}
export function exportCsv(rows: Row[], columns: string[]) {
  return Papa.unparse({
    fields: columns,
    data: rows.map((r) =>
      columns.map((c) => {
        const v = r[c] || "";
        return !numeric(v) && /^[=+\-@\t\r]/.test(v) ? `'${v}` : v;
      }),
    ),
  });
}
