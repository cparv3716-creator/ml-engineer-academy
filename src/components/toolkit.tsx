"use client";
import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import {
  ArrowRight,
  ArrowUpRight,
  Bookmark,
  Check,
  Code2,
  Download,
  MessageSquare,
  Search,
  Send,
  Target,
  Clock3,
  Trash2,
} from "lucide-react";
import { useProgress } from "./providers";
import { PageHeading } from "./dashboard";
import { Button } from "./ui/button";
import { lessons } from "@/lib/curriculum";
import {
  localDate,
  streak,
  parseProgress,
  reconcileCurriculumProgress,
} from "@/lib/progress";
import { download } from "@/lib/utils";
import { askTutor } from "@/lib/tutor";
const projects = [
  {
    id: "delivery",
    title: "Delivery time predictor",
    desc: "Fit a linear regression baseline, inspect residuals and explain your results.",
    skills: "Python · Regression · Evaluation",
    steps: [
      "Define the prediction task",
      "Prepare a train/test split",
      "Fit a baseline model",
      "Evaluate MSE on held-out data",
      "Document limitations",
    ],
  },
  {
    id: "data-audit",
    title: "A dataset worth trusting",
    desc: "Audit a CSV for missing values, duplicates and suspicious distributions.",
    skills: "Pandas · EDA · Data quality",
    steps: [
      "Choose a dataset",
      "Inspect column types",
      "Analyze missingness and duplicates",
      "Explore distributions",
      "Export and explain a cleaning strategy",
    ],
  },
  {
    id: "model-card",
    title: "The model card",
    desc: "Design a clear evaluation and deployment plan for a hypothetical model.",
    skills: "System design · MLOps · Responsible ML",
    steps: [
      "Define intended use",
      "Choose metrics and slices",
      "Describe dataset limitations",
      "Plan monitoring and rollback",
      "Write a model card",
    ],
  },
];
export function Projects() {
  const { progress, update } = useProgress();
  return (
    <>
      <PageHeading
        eyebrow="MAKE YOUR KNOWLEDGE TANGIBLE"
        title="Build something you can explain."
        description="Project briefs with local checklists. Completion is self-reported, with no automated grading."
      />
      <div className="content-grid">
        {projects.map((p) => (
          <section key={p.id} className="panel content-card">
            <Code2 size={25} />
            <h2>{p.title}</h2>
            <p>{p.desc}</p>
            <span className="eyebrow" style={{ fontSize: 8 }}>
              {p.skills}
            </span>
            <progress
              max={p.steps.length}
              value={(progress.projects[p.id] || []).length}
              aria-label={`${p.title} checklist progress`}
            />
            <div>
              {p.steps.map((s, i) => (
                <label className="project-check" key={s}>
                  <input
                    type="checkbox"
                    checked={(progress.projects[p.id] || []).includes(
                      String(i),
                    )}
                    onChange={() =>
                      update((old) => {
                        const current = old.projects[p.id] || [];
                        return {
                          ...old,
                          projects: {
                            ...old.projects,
                            [p.id]: current.includes(String(i))
                              ? current.filter((x) => x !== String(i))
                              : [...current, String(i)],
                          },
                        };
                      })
                    }
                  />
                  {s}
                </label>
              ))}
            </div>
            <Link href="/studio" className="text-link">
              Open coding studio <ArrowUpRight size={15} />
            </Link>
          </section>
        ))}
      </div>
    </>
  );
}
export function ProgressPage() {
  const { progress, update, ready } = useProgress();
  const [minutes, setMinutes] = useState(30),
    [date, setDate] = useState(localDate()),
    [message, setMessage] = useState("");
  return (
    <>
      <PageHeading
        eyebrow="YOUR EFFORT ADDS UP"
        title="Progress, at your own pace."
        description="A private record on this device. No cloud sync or account is connected."
      />
      <div className="data-summary">
        {[
          [progress.completed.length, "Completed lessons"],
          [
            progress.sessions.reduce((n, s) => n + s.minutes, 0),
            "Minutes studied",
          ],
          [streak(progress.sessions), "Day streak"],
          [Object.keys(progress.scores).length, "Quizzes attempted"],
        ].map(([v, l]) => (
          <div className="panel" key={l}>
            <strong>{ready ? v : "—"}</strong>
            <small>{l}</small>
          </div>
        ))}
      </div>
      <section className="panel">
        <div className="section-heading" style={{ padding: "22px 22px 0" }}>
          <h2>Record a study session</h2>
          <Clock3 size={18} />
        </div>
        <form
          className="progress-form"
          onSubmit={(e) => {
            e.preventDefault();
            if (minutes < 1 || minutes > 480 || !date || date > localDate()) {
              setMessage(
                "Choose a valid past or current date and 1–480 minutes.",
              );
              return;
            }
            update((p) => ({
              ...p,
              sessions: [...p.sessions, { date, minutes }],
            }));
            setMessage(`Recorded ${minutes} minutes on ${date}.`);
          }}
        >
          <label>
            Date
            <input
              type="date"
              aria-label="Study session date"
              required
              max={localDate()}
              value={date}
              onChange={(e) => setDate(e.target.value)}
            />
          </label>
          <label>
            Minutes
            <input
              type="number"
              aria-label="Study session minutes"
              required
              min={1}
              max={480}
              value={minutes}
              onChange={(e) => setMinutes(Number(e.target.value))}
            />
          </label>
          <Button type="submit">
            Record session <Check size={14} />
          </Button>
          <p role="status">{message}</p>
        </form>
      </section>
      <div className="progress-actions">
        <Button
          variant="outline"
          onClick={() =>
            download(
              "ml-academy-progress.json",
              JSON.stringify(progress, null, 2),
              "application/json",
            )
          }
        >
          <Download size={15} />
          Export progress backup
        </Button>
        <label className="button button-outline" style={{ cursor: "pointer" }}>
          Restore backup
          <input
            type="file"
            accept="application/json,.json"
            className="sr-only"
            aria-label="Restore progress backup"
            onChange={async (e) => {
              const file = e.target.files?.[0];
              if (!file) return;
              try {
                if (file.size > 5 * 1024 * 1024) throw new Error();
                const restored = reconcileCurriculumProgress(
                  parseProgress(await file.text()),
                );
                update(() => restored);
                setMessage("Backup restored on this device.");
              } catch {
                setMessage(
                  "Backup was invalid or exceeded 5 MB. Existing progress was kept.",
                );
              }
              e.target.value = "";
            }}
          />
        </label>
      </div>
      <section className="panel" style={{ padding: 22 }}>
        <h2>Your study sessions</h2>
        {progress.sessions.length ? (
          progress.sessions.map((s, i) => (
            <div className="activity-row" key={`${i}-${s.date}`}>
              <Clock3 size={15} />
              <span>
                {s.date} · {s.minutes} minutes
              </span>
              <button
                className="icon-button"
                aria-label={`Delete session ${i + 1}`}
                onClick={() =>
                  update((p) => ({
                    ...p,
                    sessions: p.sessions.filter((_, j) => i !== j),
                  }))
                }
              >
                <Trash2 size={14} />
              </button>
            </div>
          ))
        ) : (
          <div className="empty">Record your first session above.</div>
        )}
      </section>
      <section className="panel" style={{ padding: 22, marginTop: 20 }}>
        <h2>Lesson progress & quiz scores</h2>
        {lessons.map((l) => (
          <Link key={l.id} className="activity-row" href={`/lessons/${l.slug}`}>
            <span>
              {progress.completed.includes(l.id) ? (
                <Check size={15} />
              ) : (
                <Target size={15} />
              )}
            </span>
            <span>{l.title}</span>
            <small>
              {progress.scores[l.id] !== undefined
                ? `Quiz ${progress.scores[l.id]}%`
                : "Not assessed"}
            </small>
          </Link>
        ))}
      </section>
    </>
  );
}
export function Revision() {
  const { progress, update } = useProgress();
  const [tab, setTab] = useState("revision");
  const ids = tab === "bookmarks" ? progress.bookmarks : progress.completed;
  return (
    <>
      <PageHeading
        eyebrow="RETURN TO WHAT MATTERS"
        title="The second look is where it sticks."
        description="Revisit completed lessons, saved ideas and your own notes."
      />
      <div className="lab-list">
        {["revision", "bookmarks", "notes"].map((t) => (
          <button
            className={tab === t ? "selected" : ""}
            onClick={() => setTab(t)}
            key={t}
          >
            {t.charAt(0).toUpperCase() + t.slice(1)}
          </button>
        ))}
      </div>
      {tab === "notes" ? (
        <div className="content-grid">
          {Object.entries(progress.notes)
            .filter(([, v]) => v.trim())
            .map(([id, note]) => (
              <div className="panel content-card" key={id}>
                <h2>{lessons.find((l) => l.id === id)?.title || id}</h2>
                <p style={{ whiteSpace: "pre-wrap" }}>{note}</p>
                <Link className="text-link" href={`/lessons/${id}`}>
                  Return to lesson <ArrowRight size={15} />
                </Link>
              </div>
            ))}
          {!Object.values(progress.notes).some((n) => n.trim()) && (
            <div className="empty panel">
              Your personal lesson notes will appear here.
            </div>
          )}
        </div>
      ) : ids.length ? (
        <div className="panel">
          {ids.map((id) => (
            <div className="lesson-row" key={id}>
              <span>
                <Bookmark size={17} />
              </span>
              <div>
                <Link href={`/lessons/${id}`}>
                  <h3>{lessons.find((l) => l.id === id)?.title || id}</h3>
                </Link>
                <p>
                  {tab === "revision"
                    ? `Next review: ${progress.revision[id] || "Ready now"}`
                    : "Saved on this device"}
                </p>
              </div>
              {tab === "revision" ? (
                <Button
                  size="sm"
                  variant="outline"
                  style={{ marginLeft: "auto" }}
                  onClick={() => {
                    const next = new Date();
                    next.setDate(next.getDate() + 7);
                    update((p) => ({
                      ...p,
                      revision: { ...p.revision, [id]: localDate(next) },
                    }));
                  }}
                >
                  Reviewed · +7 days
                </Button>
              ) : (
                <Link href={`/lessons/${id}`} className="text-link">
                  Open <ArrowRight size={14} />
                </Link>
              )}
            </div>
          ))}
        </div>
      ) : (
        <div className="empty panel">
          <Bookmark size={26} style={{ margin: "0 auto 15px" }} />
          <h2>A space for knowledge worth keeping.</h2>
          <p>
            {tab === "revision"
              ? "Complete a lesson to add it to your revision queue."
              : "Bookmark a lesson to find it here."}
          </p>
          <Button asChild variant="outline">
            <Link href="/academy">
              Explore lessons <ArrowRight size={15} />
            </Link>
          </Button>
        </div>
      )}
    </>
  );
}
const knowledge = [
  [
    "NumPy: array vs list",
    "NumPy arrays store a single dtype and support vectorized operations. Python lists hold references to arbitrary objects. Broadcasting follows shape compatibility rules.",
    "libraries python functions",
  ],
  [
    "Pandas: DataFrame",
    "A DataFrame is a labeled two-dimensional table. Use df.info() to inspect dtypes and null counts, and df.describe() for summary statistics.",
    "libraries python data",
  ],
  [
    "Mean squared error",
    "MSE = (1/n) Σ(yᵢ − ŷᵢ)². Squaring makes larger errors count more. Units are squared target units; RMSE restores the original units.",
    "mathematics formula regression",
  ],
  [
    "Train / validation / test",
    "Fit on training data, choose hyperparameters using validation data and reserve the test set for final evaluation. Fit preprocessing only on training data.",
    "evaluation leakage",
  ],
  [
    "Gradient descent",
    "Update θ ← θ − α∇L(θ). The learning rate α controls step size. Too large a step can diverge; a small step can converge slowly.",
    "algorithm mathematics formula",
  ],
  [
    "Standardization",
    "z = (x − μ)/σ. Estimate μ and σ on the training data and reuse them for validation and test. Constant features need special handling.",
    "data preprocessing mathematics",
  ],
  [
    "Python: sorted vs list.sort",
    "sorted(iterable) returns a new sorted list. list.sort() modifies the list in place and returns None. Both accept key and reverse arguments.",
    "functions python",
  ],
  [
    "Softmax stability",
    "Subtract the maximum logit before exponentiating. This preserves probabilities while avoiding overflow: exp(zᵢ−max(z))/Σ exp(zⱼ−max(z)).",
    "formula mathematics deep learning",
  ],
];
const interviews = [
  [
    "How do you identify data leakage?",
    "Audit when each feature becomes available. Keep related users, sessions or time periods in the appropriate split. Fit preprocessing on training folds only. Look for unexpectedly strong performance and future-derived signals.",
  ],
  [
    "How would you handle class imbalance?",
    "Choose metrics aligned with error costs, such as precision-recall and per-class recall. Use stratified or time-aware splits as appropriate. Consider weights, resampling within training folds and threshold tuning on validation data.",
  ],
  [
    "When would you prefer linear regression to a neural network?",
    "Start with a simple baseline when data is tabular, limited or interpretability matters. Compare held-out error, latency and maintenance cost before choosing extra complexity.",
  ],
  [
    "Why does regularization help?",
    "A penalty constrains fitted parameters and trades some training fit for lower variance. Tune strength with validation. Ridge shrinks coefficients; Lasso can set some to zero.",
  ],
  [
    "How would you deploy a model safely?",
    "Version preprocessing and the model together, validate inputs, define latency/error budgets, use staged rollout and rollback, and monitor data drift and delayed ground-truth metrics.",
  ],
  [
    "Explain attention without jargon.",
    "Each token scores the other tokens for relevance, normalizes those scores into weights, then takes a weighted combination of their information. Q, K and V are learned representations used to do this.",
  ],
];
export function Knowledge({ interview = false }: { interview?: boolean }) {
  const [query, setQuery] = useState("");
  const items = interview ? interviews : knowledge;
  return (
    <>
      <PageHeading
        eyebrow={
          interview ? "EXPLAIN YOUR THINKING" : "A REFERENCE FOR CURIOUS MINDS"
        }
        title={
          interview
            ? "Good answers start with understanding."
            : "Find the idea you’re looking for."
        }
        description={
          interview
            ? "Practice explaining decisions, assumptions and tradeoffs. Sample questions for independent study."
            : "A small, searchable demo reference. Use global search for lessons, labs and projects."
        }
      />
      <div className="knowledge-search">
        <Search size={19} style={{ marginTop: 10, color: "var(--muted)" }} />
        <input
          aria-label={
            interview ? "Search interview questions" : "Search knowledge base"
          }
          placeholder="Search concepts, formulas, functions…"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />
      </div>
      {items
        .filter((i) => i.join(" ").toLowerCase().includes(query.toLowerCase()))
        .map(([title, answer]) => (
          <details className="panel faq" key={title}>
            <summary>{title}</summary>
            <p>{answer}</p>
            <Link
              href={
                title.toLowerCase().includes("regression")
                  ? "/lessons/supervised-simple-linear-regression"
                  : "/visualizations"
              }
              className="text-link"
              style={{ marginTop: 15 }}
            >
              Explore related concepts <ArrowUpRight size={14} />
            </Link>
          </details>
        ))}
      {!items.some((i) =>
        i.join(" ").toLowerCase().includes(query.toLowerCase()),
      ) && (
        <div className="empty panel">
          No matching entries. Try another term.
        </div>
      )}
    </>
  );
}
export function Tutor() {
  const [prompt, setPrompt] = useState(""),
    [answer, setAnswer] = useState(""),
    [error, setError] = useState(""),
    [busy, setBusy] = useState(false);
  const abort = useRef<AbortController | null>(null);
  useEffect(() => () => abort.current?.abort(), []);
  const connected = !!process.env.NEXT_PUBLIC_TUTOR_API_URL;
  return (
    <>
      <PageHeading
        eyebrow="A LITTLE GUIDANCE GOES A LONG WAY"
        title="A thinking partner, coming soon."
        description="Prepare your question. The tutor interface is ready for a future AI service."
      />
      <div className="notice">
        {connected
          ? "Tutor endpoint configured. Responses come from your connected service."
          : "Preview interface · No AI service connected. No generated answers or hidden API calls."}
      </div>
      <div className="tutor-layout">
        <aside className="panel tutor-prompts">
          <h2>Start with a question</h2>
          {[
            "Explain a concept",
            "Simplify the mathematics",
            "Debug my code",
            "Generate exercises",
            "Quiz me",
            "Compare algorithms",
            "Explain an error",
          ].map((p) => (
            <button key={p} onClick={() => setPrompt(`${p}: `)}>
              {p}
              <ArrowUpRight size={13} style={{ float: "right" }} />
            </button>
          ))}
        </aside>
        <section className="panel tutor-conversation">
          <MessageSquare size={32} />
          <h2>What are you working through?</h2>
          <p>Share the concept, code or error you want to understand.</p>
          {answer && (
            <div className="tutor-answer" role="status">
              {answer}
            </div>
          )}
          {error && (
            <div role="alert" className="notice danger">
              {error}
            </div>
          )}
          <form
            onSubmit={async (e) => {
              e.preventDefault();
              if (!prompt.trim() || busy) return;
              setBusy(true);
              setError("");
              abort.current = new AbortController();
              const timeout = setTimeout(() => abort.current?.abort(), 30000);
              try {
                setAnswer(await askTutor(prompt, abort.current.signal));
              } catch (e) {
                setError(e instanceof Error ? e.message : "Tutor unavailable.");
              } finally {
                clearTimeout(timeout);
                setBusy(false);
              }
            }}
          >
            <textarea
              aria-label="Message for AI tutor"
              value={prompt}
              onChange={(e) => setPrompt(e.target.value)}
              placeholder="Help me understand why gradient descent…"
              maxLength={12000}
            />
            <Button type="submit" disabled={busy || !prompt.trim()}>
              <Send size={14} />
              {busy
                ? "Waiting for service…"
                : connected
                  ? "Send question"
                  : "Check tutor connection"}
            </Button>
          </form>
        </section>
      </div>
    </>
  );
}
