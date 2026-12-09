"use client";
import { useState } from "react";
import { experimentIds, type ExperimentId } from "@/lib/interactive-contract";
import { computeExperiment, controlsFor, neuron } from "@/lib/experiments";
import { Plot } from "../plot";
import { InlineCode } from "./inline-code";
import { useLessonRuntime } from "./lesson-runtime";
export function SingleNeuron() {
  const [x, setX] = useState(2),
    [y, setY] = useState(1),
    [w, setW] = useState(0),
    [b, setB] = useState(0),
    [lr, setLr] = useState(0.1),
    [steps, setSteps] = useState(0);
  const state = neuron(x, w, b, y);
  const sliders: [
    string,
    number,
    (v: number) => void,
    number,
    number,
    number,
  ][] = [
    ["Neuron input", x, setX, -4, 4, 0.1],
    ["Neuron weight", w, setW, -8, 8, 0.05],
    ["Neuron bias", b, setB, -8, 8, 0.05],
    ["Learning rate", lr, setLr, 0.01, 1, 0.01],
  ];
  return (
    <div className="neuron-experiment">
      <p>
        Controls change one sigmoid neuron. Probability and stable binary
        cross-entropy are calculated immediately. Training uses simultaneous
        gradients dw=(p−y)x and db=p−y.
      </p>
      <div className="experiment-controls">
        {sliders.map(([label, value, set, min, max, step]) => (
          <label key={label}>
            {label}: {value.toFixed(3)}
            <input
              aria-label={label}
              type="range"
              min={min}
              max={max}
              step={step}
              value={value}
              onChange={(e) => {
                set(Number(e.target.value));
                setSteps(0);
              }}
            />
          </label>
        ))}
        <label>
          Target label
          <select
            aria-label="Neuron target"
            value={y}
            onChange={(e) => {
              setY(Number(e.target.value));
              setSteps(0);
            }}
          >
            <option value={0}>0</option>
            <option value={1}>1</option>
          </select>
        </label>
      </div>
      <dl className="neuron-metrics" aria-live="polite">
        <div>
          <dt>Weight</dt>
          <dd data-testid="neuron-weight">{w.toFixed(4)}</dd>
        </div>
        <div>
          <dt>Bias</dt>
          <dd>{b.toFixed(4)}</dd>
        </div>
        <div>
          <dt>Probability</dt>
          <dd data-testid="neuron-probability">{state.p.toFixed(4)}</dd>
        </div>
        <div>
          <dt>Loss</dt>
          <dd data-testid="neuron-loss">{state.loss.toFixed(4)}</dd>
        </div>
        <div>
          <dt>dw</dt>
          <dd>{state.dw.toFixed(4)}</dd>
        </div>
        <div>
          <dt>db</dt>
          <dd>{state.db.toFixed(4)}</dd>
        </div>
      </dl>
      <div
        className="probability-meter"
        aria-label={`Probability ${state.p.toFixed(4)}`}
      >
        <span style={{ width: `${state.p * 100}%` }} />
      </div>
      <div className="interactive-controls">
        <button
          onClick={() => {
            setW(w - lr * state.dw);
            setB(b - lr * state.db);
            setSteps(steps + 1);
          }}
        >
          Train one step
        </button>
        <button
          onClick={() => {
            setX(2);
            setY(1);
            setW(0);
            setB(0);
            setLr(0.1);
            setSteps(0);
          }}
        >
          Reset experiment
        </button>
        <span>Training steps: {steps}</span>
      </div>
      <p>
        A small step often lowers this one-example loss; a large rate can
        overshoot. This toy calculation is not a trained production classifier.
      </p>
    </div>
  );
}
function Calculation({ preset }: { preset: ExperimentId }) {
  const runtime = useLessonRuntime();
  const controls = controlsFor(preset),
    [a, setA] = useState(controls[0].initial),
    [b, setB] = useState(controls[1].initial),
    [text, setText] = useState(
      preset === "retrieval-ranking"
        ? "Python data"
        : "Machine learning is useful. Machine learning needs careful data.",
    );
  const textPreset = ["tokenization", "chunking", "retrieval-ranking"].includes(
    preset,
  );
  const sql = preset === "sql-operations";
  const result = sql ? null : computeExperiment(preset, a, b, text);
  const table =
    "(VALUES ('A',2),('A',6),('B',4),('B',9)) AS data(cohort,value)";
  const query =
    b === 0
      ? `SELECT * FROM ${table} WHERE value >= ${a} ORDER BY cohort,value;`
      : b === 1
        ? `SELECT cohort, AVG(value) AS mean_value, COUNT(*) AS rows FROM ${table} WHERE value >= ${a} GROUP BY cohort ORDER BY cohort;`
        : `WITH input AS (SELECT * FROM ${table}), names AS (SELECT * FROM (VALUES ('A','Alpha'),('B','Beta')) t(cohort,name)) SELECT names.name,input.value FROM input LEFT JOIN names USING(cohort) WHERE value >= ${a} ORDER BY names.name,input.value;`;
  return (
    <>
      <div className="experiment-controls">
        {controls.map((c, i) => (
          <label key={i}>
            {c.label}: {(i === 0 ? a : b).toFixed(c.step >= 1 ? 0 : 2)}
            <input
              disabled={
                c.disabled || (preset === "sql-operations" && !!runtime.busy)
              }
              aria-label={c.label}
              type="range"
              min={c.min}
              max={c.max}
              step={c.step}
              value={i === 0 ? a : b}
              onChange={(e) => (i === 0 ? setA : setB)(Number(e.target.value))}
            />
          </label>
        ))}
      </div>
      {textPreset && (
        <label>
          {preset === "retrieval-ranking" ? "Query" : "Text"}
          <textarea
            aria-label="Experiment text"
            value={text}
            maxLength={1000}
            rows={3}
            onChange={(e) => setText(e.target.value)}
          />
        </label>
      )}
      {sql ? (
        <>
          <p>
            Change the minimum value and query shape, then Run SQL. The selected
            query executes in actual DuckDB; no source results are fabricated.
          </p>
          <InlineCode
            key={query}
            id="sql-experiment"
            language="sql"
            source={query}
          />
        </>
      ) : (
        result && (
          <>
            <p>{result.explanation}</p>
            {result.data.length > 0 && (
              <Plot
                label={`${preset} calculated experiment`}
                data={result.data}
                layout={{
                  xaxis: { title: { text: result.xlabel } },
                  yaxis: { title: { text: result.ylabel } },
                  legend: { orientation: "h", y: -0.25 },
                }}
              />
            )}
            <ul className="calculation-results" aria-live="polite">
              {result.metrics.map((m, i) => (
                <li key={i}>{m}</li>
              ))}
            </ul>
          </>
        )
      )}
    </>
  );
}
export function RegisteredExperiment({
  preset,
  title,
  instructions,
}: {
  preset: ExperimentId;
  title?: string;
  instructions?: string;
}) {
  if (!experimentIds.includes(preset))
    return <p role="alert">Unregistered experiment.</p>;
  return (
    <section className="registered-experiment" data-preset={preset}>
      <h3>{title || preset.replaceAll("-", " ")}</h3>
      {instructions && <p>{instructions}</p>}
      {preset === "single-neuron" ? (
        <SingleNeuron />
      ) : (
        <Calculation key={preset} preset={preset} />
      )}
    </section>
  );
}
export function ExperimentExplorer() {
  const [preset, setPreset] = useState<ExperimentId>("linear-regression"),
    [open, setOpen] = useState(false);
  return (
    <section id="lesson-experiment-explorer">
      <h3>Explore another mechanism</h3>
      <p>
        Choose a registered teaching model. Existing algorithm experiments reuse
        the Visualization Lab calculations.
      </p>
      <label>
        Experiment
        <select
          aria-label="Registered experiment"
          value={preset}
          onChange={(e) => {
            setPreset(e.target.value as ExperimentId);
            setOpen(true);
          }}
        >
          {experimentIds.map((id) => (
            <option key={id} value={id}>
              {id.replaceAll("-", " ")}
            </option>
          ))}
        </select>
      </label>
      <button onClick={() => setOpen(!open)}>
        {open ? "Close experiment" : "Open experiment"}
      </button>
      {open && <RegisteredExperiment key={preset} preset={preset} />}
    </section>
  );
}
