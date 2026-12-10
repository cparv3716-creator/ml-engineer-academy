"use client";
import { useState } from "react";
import katex from "katex";
import type { DerivationStep } from "@/lib/interactive-contract";
export function Equation({ latex }: { latex: string }) {
  let html: string | null = null;
  try {
    html = katex.renderToString(latex, {
      displayMode: true,
      throwOnError: true,
      trust: false,
      strict: "error",
      output: "htmlAndMathml",
    });
  } catch {
    /* Show readable source when notation is unsupported. */
  }
  return html ? (
    <div
      className="display-equation"
      role="math"
      aria-label={latex}
      dangerouslySetInnerHTML={{ __html: html }}
    />
  ) : (
    <p role="alert">
      Unable to render this equation: <code>{latex}</code>
    </p>
  );
}
export function MathDerivation({
  title,
  steps,
  symbols,
}: {
  title: string;
  steps: DerivationStep[];
  symbols?: Record<string, string>;
}) {
  const [index, setIndex] = useState(0),
    [all, setAll] = useState(false);
  return (
    <section className="math-derivation" aria-label={title}>
      <h3>{title}</h3>
      {symbols && (
        <dl>
          {Object.entries(symbols).map(([symbol, meaning]) => (
            <div key={symbol}>
              <dt>{symbol}</dt>
              <dd>{meaning}</dd>
            </div>
          ))}
        </dl>
      )}
      <div className="interactive-controls">
        <button
          disabled={all || index === 0}
          onClick={() => setIndex(index - 1)}
        >
          Previous step
        </button>
        <span aria-live="polite">
          Step {index + 1} of {steps.length}
        </span>
        <button
          disabled={all || index === steps.length - 1}
          onClick={() => setIndex(index + 1)}
        >
          Next step
        </button>
        <button aria-pressed={all} onClick={() => setAll(!all)}>
          {all ? "Show selected step" : "Show all steps"}
        </button>
      </div>
      {(all ? steps : [steps[index]]).map((step, i) => (
        <div key={all ? i : index} className="derivation-step">
          <Equation latex={step.latex} />
          <p>{step.explanation}</p>
        </div>
      ))}
    </section>
  );
}
