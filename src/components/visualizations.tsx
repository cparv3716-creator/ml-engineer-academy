"use client";
import { useMemo, useState } from "react";
import { labNames, computeLab, type LabName } from "@/lib/labs";
import { Plot } from "./plot";
import { PageHeading } from "./dashboard";
export function Visualizations({
  initialName = "Linear regression",
}: {
  initialName?: LabName;
}) {
  const [name, setName] = useState<LabName>(initialName),
    [a, setA] = useState(1),
    [b, setB] = useState(0);
  const result = useMemo(() => computeLab(name, a, b), [name, a, b]);
  const layout = useMemo(
    () => ({
      xaxis: { title: { text: result.xlabel }, gridcolor: "#edf0ed" },
      yaxis: { title: { text: result.ylabel }, gridcolor: "#edf0ed" },
      showlegend: true,
      legend: { orientation: "h" as const, y: -0.2 },
    }),
    [result.xlabel, result.ylabel],
  );
  return (
    <>
      <PageHeading
        eyebrow="INTUITION, IN MOTION"
        title="Visualization lab"
        description="Change a parameter. Watch the calculation. Connect the dots."
      />
      <div
        className="lab-list"
        role="tablist"
        aria-label="Algorithm visualizations"
      >
        {labNames.map((l) => (
          <button
            key={l}
            role="tab"
            aria-selected={name === l}
            className={name === l ? "selected" : ""}
            onClick={() => {
              setName(l);
              setA(l === "PCA" ? 0 : 1);
              setB(0);
            }}
          >
            {l}
          </button>
        ))}
      </div>
      <div className="lab-layout">
        <aside className="panel lab-controls">
          <h2>Experiment controls</h2>
          <label>
            <span>
              Parameter A <strong>{a.toFixed(2)}</strong>
            </span>
            <input
              type="range"
              min="-4"
              max="4"
              step="0.05"
              value={a}
              aria-label="Parameter A"
              onChange={(e) => setA(Number(e.target.value))}
            />
          </label>
          <label>
            <span>
              Parameter B <strong>{b.toFixed(2)}</strong>
            </span>
            <input
              type="range"
              min="-4"
              max="4"
              step="0.05"
              value={b}
              aria-label="Parameter B"
              onChange={(e) => setB(Number(e.target.value))}
            />
          </label>
          <p>
            Parameter meanings are explained below the chart. Fixed toy datasets
            keep each experiment reproducible.
          </p>
        </aside>
        <section className="panel">
          <div className="lab-description">
            <h2>{name}</h2>
            <p>{result.explanation}</p>
          </div>
          <Plot
            label={`${name} interactive calculation`}
            data={result.data}
            layout={layout}
          />
          <div className="lab-metrics" aria-live="polite">
            {result.metrics.map((m) => (
              <span key={m}>{m}</span>
            ))}
          </div>
        </section>
      </div>
    </>
  );
}
