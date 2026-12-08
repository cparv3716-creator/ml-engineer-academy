"use client";
import { useMemo, useState } from "react";
import { Upload, Download, ArrowDownUp, Database } from "lucide-react";
import {
  columnStats,
  correlation,
  duplicateCount,
  exportCsv,
  numeric,
  parseCsv,
  type Row,
} from "@/lib/dataset";
import { download } from "@/lib/utils";
import { PageHeading } from "./dashboard";
import { Button } from "./ui/button";
import { Plot } from "./plot";
export function Datasets() {
  const [rows, setRows] = useState<Row[]>([]),
    [columns, setColumns] = useState<string[]>([]),
    [name, setName] = useState(""),
    [error, setError] = useState(""),
    [query, setQuery] = useState(""),
    [sort, setSort] = useState({ key: "", asc: true }),
    [dedupe, setDedupe] = useState(false),
    [dropMissing, setDropMissing] = useState(false),
    [x, setX] = useState(""),
    [y, setY] = useState(""),
    [chart, setChart] = useState("histogram");
  const filtered = useMemo(() => {
    let r = rows.filter((r) =>
      columns.some((c) =>
        (r[c] || "").toLowerCase().includes(query.toLowerCase()),
      ),
    );
    if (dropMissing)
      r = r.filter((r) => columns.every((c) => (r[c] || "").trim()));
    if (dedupe) {
      const seen = new Set<string>();
      r = r.filter((row) => {
        const key = JSON.stringify(columns.map((c) => row[c] || ""));
        if (seen.has(key)) return false;
        seen.add(key);
        return true;
      });
    }
    if (sort.key)
      r = [...r].sort((a, b) => {
        const av = a[sort.key] || "",
          bv = b[sort.key] || "";
        return (
          (numeric(av) && numeric(bv)
            ? Number(av) - Number(bv)
            : av.localeCompare(bv)) * (sort.asc ? 1 : -1)
        );
      });
    return r;
  }, [rows, columns, query, sort, dedupe, dropMissing]);
  const stats = useMemo(
      () => columns.map((c) => ({ column: c, ...columnStats(filtered, c) })),
      [columns, filtered],
    ),
    nums = stats.filter((s) => s.type === "Numerical").map((s) => s.column);
  async function upload(file: File | undefined) {
    if (!file) return;
    if (file.size > 5 * 1024 * 1024) {
      setError("File exceeds the 5 MB browser limit.");
      return;
    }
    try {
      const parsed = parseCsv(await file.text());
      setRows(parsed.rows);
      setColumns(parsed.columns);
      setName(file.name);
      setQuery("");
      setSort({ key: "", asc: true });
      setDedupe(false);
      setDropMissing(false);
      setError("");
      const numerical = parsed.columns.filter(
        (c) => columnStats(parsed.rows, c).type === "Numerical",
      );
      setX(numerical[0] || "");
      setY(numerical[1] || numerical[0] || "");
    } catch (e) {
      setError(e instanceof Error ? e.message : "Unable to parse CSV.");
    }
  }
  return (
    <>
      <PageHeading
        eyebrow="EVERY DATASET HAS A STORY"
        title="Dataset explorer"
        description="Bring your data. Find the patterns. CSV processing stays in your browser."
      />
      <div className="upload-zone">
        <Upload size={28} />
        <h2>A fresh perspective starts with your data.</h2>
        <p>
          CSV only · Maximum 5 MB / 50,000 rows · First row must contain unique
          headers
        </p>
        <input
          type="file"
          accept=".csv,text/csv"
          aria-label="Upload CSV dataset"
          onChange={(e) => upload(e.target.files?.[0])}
        />
      </div>
      {error && (
        <div role="alert" className="notice danger">
          {error}
        </div>
      )}
      {name ? (
        <>
          <div className="section-heading standalone" style={{ marginTop: 25 }}>
            <h2>
              <Database
                size={17}
                style={{ display: "inline", marginRight: 8 }}
              />
              {name}
            </h2>
            <Button
              variant="outline"
              size="sm"
              onClick={() =>
                download(
                  `cleaned-${name}`,
                  exportCsv(filtered, columns),
                  "text/csv",
                )
              }
            >
              <Download size={14} /> Export cleaned CSV
            </Button>
          </div>
          <div className="data-summary">
            {[
              [filtered.length, "Visible rows"],
              [columns.length, "Columns"],
              [stats.reduce((n, s) => n + s.missing, 0), "Missing cells"],
              [duplicateCount(filtered, columns), "Duplicate rows"],
            ].map(([v, l]) => (
              <div className="panel" key={l}>
                <strong>{v.toLocaleString()}</strong>
                <small>{l}</small>
              </div>
            ))}
          </div>
          <div className="panel">
            <div className="tool-bar">
              <input
                aria-label="Filter dataset"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Filter across all columns…"
              />
              <label style={{ fontSize: 11 }}>
                <input
                  type="checkbox"
                  checked={dedupe}
                  onChange={(e) => setDedupe(e.target.checked)}
                />{" "}
                Remove duplicates
              </label>
              <label style={{ fontSize: 11 }}>
                <input
                  type="checkbox"
                  checked={dropMissing}
                  onChange={(e) => setDropMissing(e.target.checked)}
                />{" "}
                Drop rows with missing values
              </label>
            </div>
            <div className="table-scroll">
              <table className="data-table">
                <caption className="sr-only">
                  Dataset preview, up to 200 visible rows
                </caption>
                <thead>
                  <tr>
                    {columns.map((c) => (
                      <th key={c}>
                        <button
                          onClick={() =>
                            setSort((s) => ({
                              key: c,
                              asc: s.key === c ? !s.asc : true,
                            }))
                          }
                        >
                          {c}{" "}
                          <ArrowDownUp
                            size={11}
                            style={{ display: "inline" }}
                          />
                          {sort.key === c ? (sort.asc ? " ↑" : " ↓") : ""}
                        </button>
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {filtered.slice(0, 200).map((r, i) => (
                    <tr key={i}>
                      {columns.map((c) => (
                        <td key={c} className={!r[c] ? "null" : ""}>
                          {r[c] || "—"}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <p className="studio-note">
              Showing {Math.min(200, filtered.length)} of {filtered.length}{" "}
              filtered rows. Statistics use all filtered rows. Export
              neutralizes spreadsheet formula prefixes.
            </p>
          </div>
          <div className="dataset-columns">
            {stats.map((s) => (
              <div className="panel column-stat" key={s.column}>
                <h3>
                  {s.column} <span className="pill neutral">{s.type}</span>
                </h3>
                <p>
                  {s.missing} missing · {s.unique} unique
                </p>
                {s.mean !== null && (
                  <p>
                    Mean {s.mean.toFixed(3)} · Min {s.min} · Max {s.max}
                  </p>
                )}
              </div>
            ))}
          </div>
          {nums.length > 0 ? (
            <div className="panel">
              <div className="tool-bar">
                <select
                  aria-label="Dataset chart type"
                  value={chart}
                  onChange={(e) => setChart(e.target.value)}
                >
                  {["histogram", "box", "scatter", "correlation"].map((c) => (
                    <option key={c}>{c}</option>
                  ))}
                </select>
                <label>
                  X / Column{" "}
                  <select
                    aria-label="Chart X column"
                    value={x}
                    onChange={(e) => setX(e.target.value)}
                  >
                    {nums.map((c) => (
                      <option key={c}>{c}</option>
                    ))}
                  </select>
                </label>
                {chart === "scatter" && (
                  <label>
                    Y{" "}
                    <select
                      aria-label="Chart Y column"
                      value={y}
                      onChange={(e) => setY(e.target.value)}
                    >
                      {nums.map((c) => (
                        <option key={c}>{c}</option>
                      ))}
                    </select>
                  </label>
                )}
              </div>
              <Plot
                label={`${chart} of uploaded dataset`}
                data={
                  chart === "correlation"
                    ? [
                        {
                          type: "heatmap",
                          x: nums,
                          y: nums,
                          z: nums.map((a) =>
                            nums.map((b) => correlation(filtered, a, b)),
                          ),
                          zmin: -1,
                          zmax: 1,
                          colorscale: "RdBu",
                          reversescale: true,
                        },
                      ]
                    : chart === "scatter"
                      ? [
                          {
                            type: "scatter",
                            mode: "markers",
                            x: filtered
                              .filter((r) => numeric(r[x]) && numeric(r[y]))
                              .map((r) => Number(r[x])),
                            y: filtered
                              .filter((r) => numeric(r[x]) && numeric(r[y]))
                              .map((r) => Number(r[y])),
                          },
                        ]
                      : chart === "box"
                        ? [
                            {
                              type: "box",
                              y: columnStats(filtered, x).values,
                              name: x,
                            },
                          ]
                        : [
                            {
                              type: "histogram",
                              x: columnStats(filtered, x).values,
                              name: x,
                            },
                          ]
                }
              />
            </div>
          ) : (
            <div className="notice">
              No numerical columns are available for charts.
            </div>
          )}
        </>
      ) : (
        <div className="empty">
          <p>No dataset loaded. Your files are never uploaded to an API.</p>
        </div>
      )}
    </>
  );
}
