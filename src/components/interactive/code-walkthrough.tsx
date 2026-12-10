"use client";
import { useState } from "react";
import type { WalkthroughStep } from "@/lib/interactive-contract";
export function CodeWalkthrough({
  source,
  title,
  steps,
}: {
  source: string;
  title: string;
  steps: WalkthroughStep[];
}) {
  const [index, setIndex] = useState(0),
    step = steps[index];
  return (
    <section className="code-walkthrough" aria-label={title}>
      <h4>{title}</h4>
      <p className="muted">
        Authored walkthrough of the original source. Not runtime debugging;
        edited code does not change these explanations.
      </p>
      <pre aria-label="Walkthrough source">
        {source.split("\n").map((line, i) => (
          <span
            className={
              "walkthrough-line" +
              (i + 1 >= step.lineStart && i + 1 <= step.lineEnd
                ? " highlight-line"
                : "")
            }
            data-highlighted={i + 1 >= step.lineStart && i + 1 <= step.lineEnd}
            key={i}
          >
            <span className="line-number">{i + 1}</span>
            {line || " "}
          </span>
        ))}
      </pre>
      <p aria-live="polite">{step.explanation}</p>
      <div className="interactive-controls">
        <button disabled={index === 0} onClick={() => setIndex(index - 1)}>
          Previous explanation
        </button>
        <span>
          {index + 1} / {steps.length} · Lines {step.lineStart}–{step.lineEnd}
        </span>
        <button
          disabled={index === steps.length - 1}
          onClick={() => setIndex(index + 1)}
        >
          Next explanation
        </button>
      </div>
    </section>
  );
}
