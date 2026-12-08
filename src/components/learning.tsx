"use client";
import Link from "next/link";
import { useState } from "react";
import {
  ArrowRight,
  ArrowUpRight,
  BookOpen,
  Bookmark,
  Check,
  ChevronRight,
  GraduationCap,
  Route,
  Code2,
  FlaskConical,
} from "lucide-react";
import {
  catalog,
  manifest,
  lessonBody,
  lessonSections,
  type LessonMeta,
} from "@/lib/curriculum";
import { useProgress } from "./providers";
import { Markdown } from "./markdown";
import { MiniRegression, LessonMediaBlock } from "./lesson-blocks";
import { PageHeading } from "./dashboard";
import { Button } from "./ui/button";
import { localDate } from "@/lib/progress";
export function Academies({ trackId }: { trackId?: string }) {
  const selected = catalog.find((c) => c[0] === trackId);
  const track = manifest.tracks.find((t) => t.id === trackId);
  return (
    <>
      <PageHeading
        eyebrow="THE LEARNING COLLECTION"
        title={selected?.[1] || "A world of things to understand."}
        description={
          selected?.[2] ||
          "From your first Python function to systems that serve millions."
        }
      />
      <div className="notice">
        Demo curriculum · Three sample lessons are available. Other tracks show
        their intended scope and await curriculum integration.
      </div>
      {selected ? (
        <>
          <section className="panel">
            <div className="section-heading" style={{ padding: 22 }}>
              <h2>Available lessons</h2>
              <span className="pill neutral">
                {track?.modules.reduce((n, m) => n + m.lessons.length, 0) || 0}{" "}
                LESSONS
              </span>
            </div>
            {track?.modules.map((m) => (
              <div key={m.id}>
                {m.lessons.map((l) => (
                  <LessonRow key={l.id} lesson={l} />
                ))}
              </div>
            )) || (
              <div className="empty">
                <BookOpen size={28} style={{ margin: "0 auto 15px" }} />
                <h2>This track is being prepared.</h2>
                <p>
                  No lessons are published in the demo fixture. Explore the
                  Python foundations while the curriculum is integrated.
                </p>
                <Link href="/academy/python" className="button button-outline">
                  Explore Python <ArrowRight size={15} />
                </Link>
              </div>
            )}
          </section>
          <div className="progress-actions">
            <Button asChild variant="outline">
              <Link
                href={trackId === "mathematics" ? "/visualizations" : "/studio"}
              >
                <FlaskConical size={16} />
                Open a hands-on lab
              </Link>
            </Button>
            <Button asChild variant="outline">
              <Link href="/academy">All academies</Link>
            </Button>
          </div>
        </>
      ) : (
        <div className="content-grid">
          {catalog.map(([id, title, desc, group], i) => (
            <Link
              className="panel content-card"
              href={`/academy/${id}`}
              key={id}
            >
              <span className="eyebrow">
                {String(i + 1).padStart(2, "0")} / {group}
              </span>
              <GraduationCap size={25} />
              <h2>{title}</h2>
              <p>{desc}</p>
              <span className="text-link">
                {manifest.tracks.some((t) => t.id === id)
                  ? "Explore sample lessons"
                  : "Preview track"}{" "}
                <ArrowUpRight size={15} />
              </span>
            </Link>
          ))}
        </div>
      )}
    </>
  );
}
function LessonRow({ lesson }: { lesson: LessonMeta }) {
  const { progress } = useProgress();
  return (
    <Link href={`/lessons/${lesson.slug}`} className="lesson-row">
      <span>
        {progress.completed.includes(lesson.id) ? (
          <Check size={17} />
        ) : (
          <BookOpen size={17} />
        )}
      </span>
      <div>
        <h3>{lesson.title}</h3>
        <p>
          {lesson.level} · {lesson.estimatedMinutes} min · Sample lesson
        </p>
      </div>
      <ChevronRight size={17} />
    </Link>
  );
}
export function Roadmap() {
  return (
    <>
      <PageHeading
        eyebrow="THE BIG PICTURE"
        title="Your path from curious to capable."
        description="Build foundations, develop intuition, then take your models into the world."
      />
      <div className="notice">
        Roadmap preview · Only the Python and linear regression sample lessons
        are currently published.
      </div>
      {[
        "Foundations",
        "Machine learning",
        "Specializations",
        "Engineering",
      ].map((g, i) => (
        <section className="track-group" key={g}>
          <div className="section-heading standalone">
            <h2>
              <span className="muted">{String(i + 1).padStart(2, "0")} / </span>
              {g}
            </h2>
          </div>
          <div className="content-grid">
            {catalog
              .filter((c) => c[3] === g)
              .map((c) => (
                <Link
                  className="panel content-card"
                  href={`/academy/${c[0]}`}
                  key={c[0]}
                >
                  <Route size={22} />
                  <h2>{c[1]}</h2>
                  <p>{c[2]}</p>
                  <span className="text-link">
                    Explore track <ArrowRight size={14} />
                  </span>
                </Link>
              ))}
          </div>
        </section>
      ))}
    </>
  );
}
export const questions = [
  {
    id: "python-variables",
    question: "What does type(3).__name__ return?",
    options: ["float", "int", "str", "number"],
    correct: 1,
    explanation:
      '3 is an integer literal. type(3).__name__ returns the string "int".',
  },
  {
    id: "python-functions",
    question: "What does a function return when it has no return statement?",
    options: ["0", "An empty string", "None", "The last expression"],
    correct: 2,
    explanation:
      "Python returns None when execution reaches the end without a return value.",
  },
  {
    id: "linear-regression",
    question: "What does ordinary least squares minimize?",
    options: [
      "The largest residual",
      "The sum of squared residuals",
      "The number of features",
      "The slope",
    ],
    correct: 1,
    explanation:
      "OLS minimizes the sum of squared residuals. Dividing by n gives MSE and does not change the optimum.",
  },
];
export function Quiz({ id }: { id: string }) {
  const q = questions.find((q) => q.id === id) || questions[0];
  const [answer, setAnswer] = useState<number | null>(null),
    [submitted, setSubmitted] = useState(false);
  const { update, progress } = useProgress();
  return (
    <section className="assessment panel">
      <p className="eyebrow">KNOWLEDGE CHECK · SAMPLE QUESTION</p>
      <h3 style={{ marginTop: 12 }}>{q.question}</h3>
      <fieldset style={{ border: 0, padding: 0 }}>
        <legend className="sr-only">Choose one answer</legend>
        <div className="quiz-options">
          {q.options.map((o, i) => (
            <label key={o}>
              <input
                type="radio"
                name={`quiz-${id}`}
                checked={answer === i}
                disabled={submitted}
                onChange={() => setAnswer(i)}
              />
              {o}
            </label>
          ))}
        </div>
      </fieldset>
      {submitted ? (
        <>
          <div className="quiz-feedback" role="status">
            <strong>
              {answer === q.correct ? "Correct." : "Keep exploring."}
            </strong>{" "}
            {q.explanation}
            <p>Saved score: {progress.scores[q.id]}%</p>
          </div>
          <Button
            variant="outline"
            size="sm"
            style={{ marginTop: 12 }}
            onClick={() => {
              setSubmitted(false);
              setAnswer(null);
            }}
          >
            Try again
          </Button>
        </>
      ) : (
        <Button
          disabled={answer === null}
          onClick={() => {
            setSubmitted(true);
            update((p) => ({
              ...p,
              scores: { ...p.scores, [q.id]: answer === q.correct ? 100 : 0 },
            }));
          }}
        >
          Check answer
        </Button>
      )}
    </section>
  );
}
export function Lesson({ lesson }: { lesson: LessonMeta }) {
  const { progress, update } = useProgress();
  const bookmarked = progress.bookmarks.includes(lesson.id),
    completed = progress.completed.includes(lesson.id);
  function toggle(key: "completed" | "bookmarks") {
    update((p) => ({
      ...p,
      [key]: p[key].includes(lesson.id)
        ? p[key].filter((id) => id !== lesson.id)
        : [...p[key], lesson.id],
      ...(key === "completed" && !completed
        ? {
            revision: {
              ...p.revision,
              [lesson.id]: localDate(new Date(Date.now() + 86400000)),
            },
          }
        : {}),
    }));
  }
  return (
    <>
      <PageHeading
        eyebrow="SAMPLE LESSON · DEMO CURRICULUM"
        title={lesson.title}
        description={`${lesson.level} · ${lesson.estimatedMinutes} minutes · Your notes and progress stay on this device`}
      >
        <Button variant="outline" onClick={() => toggle("bookmarks")}>
          <Bookmark size={15} fill={bookmarked ? "currentColor" : "none"} />
          {bookmarked ? "Bookmarked" : "Bookmark"}
        </Button>
      </PageHeading>
      <div className="lesson-layout">
        <div>
          <article className="panel lesson-article">
            <Markdown interactive={<MiniRegression />}>
              {lessonBody(lesson.id)}
            </Markdown>
            <LessonMediaBlock
              media={{
                type: "diagram",
                title: "From an idea to a reliable prediction",
                steps: [
                  "Define the problem",
                  "Inspect the data",
                  "Build a baseline",
                  "Evaluate on unseen data",
                ],
              }}
            />
            <div className="progress-actions">
              <Button asChild>
                <Link href="/studio">
                  <Code2 size={16} />
                  Try the code
                </Link>
              </Button>
              <Button asChild variant="outline">
                <Link href="/visualizations">
                  Open visualization lab <ArrowUpRight size={15} />
                </Link>
              </Button>
            </div>
          </article>
          <Quiz id={lesson.id} />
        </div>
        <aside className="lesson-sidebar">
          <div className="panel">
            <h3>IN THIS LESSON</h3>
            <nav aria-label="Lesson sections">
              {lessonSections.map((s) => (
                <a key={s} href={`#${s.toLowerCase().replaceAll(" ", "-")}`}>
                  {s}
                </a>
              ))}
            </nav>
          </div>
          <div className="panel">
            <h3>Your personal notes</h3>
            <textarea
              aria-label="Personal lesson notes"
              rows={8}
              value={progress.notes[lesson.id] || ""}
              onChange={(e) =>
                update((p) => ({
                  ...p,
                  notes: { ...p.notes, [lesson.id]: e.target.value },
                }))
              }
              placeholder="What clicked? What do you want to revisit?"
            />
            <small>Saved locally as you type. No account or cloud sync.</small>
          </div>
          <div className="panel">
            <h3>
              {completed ? "A step forward." : "Ready for your next step?"}
            </h3>
            <p
              className="muted"
              style={{ fontSize: 11, margin: "10px 0 15px" }}
            >
              Mark a lesson complete when you feel confident explaining it.
            </p>
            <Button
              className="full-width"
              variant={completed ? "outline" : "default"}
              onClick={() => toggle("completed")}
            >
              <Check size={15} />
              {completed ? "Completed · undo" : "Mark as complete"}
            </Button>
          </div>
        </aside>
      </div>
    </>
  );
}
export function Assessments() {
  return (
    <>
      <PageHeading
        eyebrow="CHECK YOUR UNDERSTANDING"
        title="Make the knowledge stick."
        description="Low-stakes questions. Useful explanations. Scores saved on this device."
      />
      {questions.map((q) => (
        <Quiz id={q.id} key={q.id} />
      ))}
    </>
  );
}
