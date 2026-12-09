"use client";
import { useState } from "react";
import { useProgress } from "../providers";
import type { LessonQuestion } from "@/lib/interactive-contract";
import { Markdown } from "../markdown";
import { InlineCode } from "./inline-code";
export function KnowledgeCheck({
  id,
  prompt,
  options,
  correctIndex,
  explanation,
}: {
  id: string;
  prompt: string;
  options: string[];
  correctIndex: number;
  explanation: string;
}) {
  const { progress, update, ready } = useProgress(),
    [choice, setChoice] = useState<number | null>(null),
    [submitted, setSubmitted] = useState(false);
  const correct = choice === correctIndex;
  return (
    <section className="knowledge-check" data-question-id={id}>
      <Markdown>{prompt}</Markdown>
      <fieldset>
        <legend>Choose one answer</legend>
        {options.map((o, i) => (
          <label key={i}>
            <input
              type="radio"
              name={id}
              checked={choice === i}
              disabled={submitted || !ready}
              onChange={() => setChoice(i)}
            />
            {o}
          </label>
        ))}
      </fieldset>
      <div className="interactive-controls">
        <button
          disabled={choice === null || submitted || !ready}
          onClick={() => {
            setSubmitted(true);
            update((p) => ({
              ...p,
              scores: { ...p.scores, [id]: correct ? 100 : 0 },
            }));
          }}
        >
          Check answer
        </button>
        <button
          onClick={() => {
            setSubmitted(false);
            setChoice(null);
          }}
        >
          Retry
        </button>
      </div>
      {submitted && (
        <div role="status">
          <strong>{correct ? "Correct." : "Try again."}</strong>
          <Markdown>{explanation}</Markdown>
        </div>
      )}
      {progress.scores[id] !== undefined && (
        <small>Saved locally: {progress.scores[id]}% · practice feedback</small>
      )}
    </section>
  );
}
export function NumericalAnswer({
  id,
  prompt,
  expected,
  tolerance,
  explanation,
}: {
  id: string;
  prompt: string;
  expected: number;
  tolerance: number;
  explanation: string;
}) {
  const [value, setValue] = useState(""),
    [feedback, setFeedback] = useState("");
  const { update, ready } = useProgress();
  return (
    <section className="knowledge-check">
      <Markdown>{prompt}</Markdown>
      <label>
        Numerical answer
        <input
          aria-label={`Numerical answer ${id}`}
          inputMode="decimal"
          value={value}
          onChange={(e) => {
            setValue(e.target.value);
            setFeedback("");
          }}
        />
      </label>
      <p>Absolute tolerance: {tolerance}</p>
      <button
        disabled={!ready || !value.trim()}
        onClick={() => {
          const n = Number(value);
          if (!Number.isFinite(n)) {
            setFeedback("Enter a finite number.");
            return;
          }
          const correct = Math.abs(n - expected) <= tolerance;
          setFeedback(
            correct
              ? "Correct. " + explanation
              : "Outside the tolerance. Check the signs, units and denominator.",
          );
          update((p) => ({
            ...p,
            scores: { ...p.scores, [id]: correct ? 100 : 0 },
          }));
        }}
      >
        Check numerical answer
      </button>
      <button
        onClick={() => {
          setValue("");
          setFeedback("");
        }}
      >
        Retry
      </button>
      <p role="status">{feedback}</p>
    </section>
  );
}
const backpropChecks = `import math
for _x,_w,_b,_y in [(2.,0.,0.,1.),(2.,0.,0.,0.),(-1.,0.5,0.1,1.)]:
    _p=1/(1+math.exp(-(_w*_x+_b)))
    _actual=gradients(_x,_w,_b,_y)
    assert len(_actual)==2
    assert abs(_actual[0]-(_p-_y)*_x)<1e-8, 'Incorrect weight gradient'
    assert abs(_actual[1]-(_p-_y))<1e-8, 'Incorrect bias gradient'
print('All 3 deterministic gradient checks passed.')`;
function WrittenPractice({ q }: { q: LessonQuestion }) {
  const [answer, setAnswer] = useState(""),
    [hint, setHint] = useState(0),
    [revealed, setRevealed] = useState(false);
  const { progress, update, ready } = useProgress();
  const backprop = q.id === "backprop-coding";
  const coding = ["coding", "debugging"].includes(q.type);
  return (
    <section className="written-practice" data-question-id={q.id}>
      <p className="eyebrow">
        {q.type} · {q.id}
      </p>
      <Markdown>{q.prompt}</Markdown>
      {backprop && (
        <NumericalAnswer
          id={q.id + ":weight-checkpoint"}
          prompt="Numerical checkpoint for this authored exercise: at x=2, w=b=0 and y=0, what is the weight gradient dw?"
          expected={1}
          tolerance={1e-8}
          explanation="The forward probability is 0.5, so dw=(p-y)x=(0.5-0)×2=1."
        />
      )}
      {coding ? (
        <>
          <p>
            {backprop
              ? "Implement gradients(x, w, b, y), returning (dw, db). The public deterministic checks use both labels and a nonzero logit."
              : "Use the editor to test your solution. This question has no registered automatic test harness; running code alone does not establish correctness."}
          </p>
          <InlineCode
            id={"challenge-" + q.id}
            language="python"
            source={
              backprop
                ? "def gradients(x, w, b, y):\n    # Return the weight and bias gradients.\n    return 0.0, 0.0"
                : "# Write your solution for " + q.id + "\n"
            }
            checks={backprop ? backpropChecks : undefined}
            onChecked={
              backprop
                ? (correct) => {
                    if (correct)
                      update((p) => ({
                        ...p,
                        scores: { ...p.scores, [q.id]: 100 },
                      }));
                  }
                : undefined
            }
          />
        </>
      ) : (
        <label>
          {q.type === "output-prediction"
            ? "Predict the output or behavior"
            : "Your reasoning"}
          <textarea
            aria-label={`Response ${q.id}`}
            rows={3}
            value={answer}
            onChange={(e) => setAnswer(e.target.value)}
          />
        </label>
      )}
      <div className="interactive-controls">
        <button disabled={hint >= 2} onClick={() => setHint(hint + 1)}>
          Next hint
        </button>
        <button onClick={() => setRevealed(!revealed)}>
          {revealed ? "Hide solution" : "Reveal solution"}
        </button>
        <button
          onClick={() => {
            setAnswer("");
            setHint(0);
            setRevealed(false);
          }}
        >
          Retry
        </button>
      </div>
      {hint > 0 && (
        <p>
          Hint 1: identify the input, output and smallest hand-checkable case in
          the prompt. Predict it before running anything.
        </p>
      )}
      {hint > 1 && (
        <p>Hint 2 (key idea): {q.explanation.split(/(?<=[.!?])\s/)[0]}</p>
      )}
      {revealed && (
        <div>
          <h4>Authored solution</h4>
          <Markdown>{q.answer}</Markdown>
          <Markdown>{q.explanation}</Markdown>
          {!backprop && (
            <>
              <p>
                Compare your response with the authored reasoning. This is
                self-review, not automated semantic grading.
              </p>
              <button
                disabled={!ready}
                onClick={() =>
                  update((p) => ({
                    ...p,
                    scores: { ...p.scores, [q.id]: 100 },
                  }))
                }
              >
                Mark understood (self-assessed)
              </button>
            </>
          )}
        </div>
      )}
      {progress.scores[q.id] !== undefined && (
        <p role="status">
          {backprop
            ? "Previously passed deterministic checks saved locally"
            : "Practice completion recorded locally"}{" "}
          · {q.id}
        </p>
      )}
    </section>
  );
}
export function AuthoredPractice({
  questions,
}: {
  questions: LessonQuestion[];
}) {
  return (
    <section id="interactive-practice" className="lesson-practice">
      <h2>Practice with the curriculum</h2>
      <p>Actual curriculum questions. Progress stays on this device.</p>
      {questions.length ? (
        questions.map((q) =>
          q.type === "mcq" ? (
            <KnowledgeCheck
              key={q.id}
              id={q.id}
              prompt={q.prompt}
              options={q.options!}
              correctIndex={q.correctOption!}
              explanation={q.explanation}
            />
          ) : q.type === "mathematical" &&
            /^-?\d+(?:\.\d+)?$/.test(q.answer.trim()) ? (
            <NumericalAnswer
              key={q.id}
              id={q.id}
              prompt={q.prompt}
              expected={Number(q.answer)}
              tolerance={1e-6 * Math.max(1, Math.abs(Number(q.answer)))}
              explanation={q.explanation}
            />
          ) : (
            <WrittenPractice key={q.id} q={q} />
          ),
        )
      ) : (
        <p>
          No structured question-bank items are registered for this lesson yet.
          Its authored exercises remain available in the article.
        </p>
      )}
    </section>
  );
}
