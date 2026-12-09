"use client";
import Link from "next/link";
import {
  LessonRuntimeProvider,
  SessionControls,
} from "./interactive/lesson-runtime";
import {
  EmbeddedInteractions,
  LessonNavigation,
  LearningStages,
} from "./interactive/lesson-enhancements";
import { AuthoredPractice } from "./interactive/knowledge-check";
import { useMemo, useState } from "react";
import {
  ArrowRight,
  ArrowUpRight,
  BookOpen,
  Bookmark,
  Check,
  ChevronRight,
  GraduationCap,
  LockKeyhole,
  Code2,
  FlaskConical,
} from "lucide-react";
import {
  catalog,
  manifest,
  curriculumCounts,
  type LessonMeta,
} from "@/lib/curriculum";
import type { LessonContent } from "@/lib/lesson-content";
import { useProgress } from "./providers";
import { Markdown } from "./markdown";
import { MiniRegression, LessonMediaBlock } from "./lesson-blocks";
import { PageHeading } from "./dashboard";
import { Button } from "./ui/button";
import { localDate } from "@/lib/progress";
export function Academies({ trackId }: { trackId?: string }) {
  const track = manifest.tracks.find((t) => t.id === trackId);
  return (
    <>
      <PageHeading
        eyebrow="THE LEARNING COLLECTION"
        title={track?.title || "A world of things to understand."}
        description={
          track?.description ||
          "Explore the complete curriculum, from foundations to production."
        }
      />
      <div className="notice">
        {curriculumCounts.tracks} tracks / {curriculumCounts.modules} modules /{" "}
        {curriculumCounts.published} published lessons /{" "}
        {curriculumCounts.planned} planned lessons. Planned lessons show
        metadata only.
      </div>
      {track ? (
        <>
          <div className="content-grid">
            {track.modules.map((m) => (
              <section className="panel" key={m.id}>
                <div className="section-heading" style={{ padding: 20 }}>
                  <div>
                    <p className="eyebrow">MODULE {m.order}</p>
                    <h2>{m.title}</h2>
                    <p>
                      {m.lessons.filter((l) => l.status === "published").length}{" "}
                      published / {m.lessons.length} total
                    </p>
                  </div>
                </div>
                {m.lessons.map((l) => (
                  <LessonRow lesson={l} key={l.id} />
                ))}
              </section>
            ))}
          </div>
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
          {catalog.map(([id, title, desc, group], i) => {
            const t = manifest.tracks.find((t) => t.id === id)!;
            return (
              <Link
                key={id}
                className="panel content-card"
                href={"/academy/" + id}
              >
                <span className="eyebrow">
                  {String(i + 1).padStart(2, "0")} / {group}
                </span>
                <GraduationCap size={25} />
                <h2>{title}</h2>
                <p>{desc}</p>
                <p>
                  {t.modules.length} modules /{" "}
                  {
                    t.modules
                      .flatMap((m) => m.lessons)
                      .filter((l) => l.status === "published").length
                  }{" "}
                  published lessons
                </p>
                <span className="text-link">
                  Explore modules <ArrowUpRight size={15} />
                </span>
              </Link>
            );
          })}
        </div>
      )}
    </>
  );
}
function LessonRow({ lesson }: { lesson: LessonMeta }) {
  const { progress } = useProgress();
  const published = lesson.status === "published";
  const body = (
    <>
      <span>
        {!published ? (
          <LockKeyhole size={17} />
        ) : progress.completed.includes(lesson.id) ? (
          <Check size={17} />
        ) : (
          <BookOpen size={17} />
        )}
      </span>
      <div>
        <h3>{lesson.title}</h3>
        <p>
          {lesson.level} / {lesson.estimatedMinutes} min /{" "}
          {published ? "Published" : "Planned / not yet available"}
        </p>
      </div>
      {published ? (
        <ChevronRight size={17} />
      ) : (
        <span className="pill neutral">PLANNED</span>
      )}
    </>
  );
  return published ? (
    <Link className="lesson-row" href={"/lessons/" + lesson.slug}>
      {body}
    </Link>
  ) : (
    <div className="lesson-row" aria-label={lesson.title + " / planned"}>
      {body}
    </div>
  );
}
export function Roadmap() {
  return (
    <>
      <PageHeading
        eyebrow="THE BIG PICTURE"
        title="Your path from curious to capable."
        description="The complete curriculum. Published lessons are ready to read; planned lessons remain a roadmap."
      />
      <div className="notice">
        {curriculumCounts.tracks} tracks / {curriculumCounts.modules} modules /{" "}
        {curriculumCounts.total} lessons / {curriculumCounts.published}{" "}
        published
      </div>
      {manifest.tracks.map((t) => (
        <section className="track-group" key={t.id}>
          <div className="section-heading standalone">
            <div>
              <p className="eyebrow">TRACK {t.order + 1}</p>
              <h2>{t.title}</h2>
            </div>
            <Link className="text-link" href={"/academy/" + t.id}>
              Open track <ArrowRight size={14} />
            </Link>
          </div>
          <div className="content-grid">
            {t.modules.map((m) => (
              <section className="panel" key={m.id} data-module-id={m.id}>
                <h3 style={{ padding: 20 }}>{m.title}</h3>
                {m.lessons.map((l) => (
                  <LessonRow lesson={l} key={l.id} />
                ))}
              </section>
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
export function Lesson({
  lesson,
  content,
}: {
  lesson: LessonMeta;
  content: LessonContent;
}) {
  const { progress, update } = useProgress();
  const walkthroughs = useMemo(
    () =>
      content.interactions?.blocks.filter((b) => b.kind === "codeWalkthrough"),
    [content.interactions],
  );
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
    <LessonRuntimeProvider key={lesson.id}>
      <>
        <PageHeading
          eyebrow="PUBLISHED CURRICULUM · INTERACTIVE LESSON"
          title={content.title}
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
              <LearningStages
                lessonId={lesson.id}
                sections={content.sections}
              />
              <SessionControls />
              {content.blocks.map((block, i) =>
                block.type === "markdown" ? (
                  <Markdown
                    key={i}
                    codeFences={block.fences}
                    walkthroughs={walkthroughs}
                  >
                    {block.source}
                  </Markdown>
                ) : block.type === "MiniRegression" ? (
                  <MiniRegression key={i} />
                ) : (
                  <LessonMediaBlock key={i} media={block.media} />
                ),
              )}
              {lesson.id === "supervised-simple-linear-regression" && (
                <section aria-label="Interactive regression companion">
                  <h2>Interactive companion</h2>
                  <p className="muted">
                    Explore the regression mechanism with a separate teaching
                    dataset.
                  </p>
                  <MiniRegression />
                </section>
              )}
              <EmbeddedInteractions content={content} lessonId={lesson.id} />
              <AuthoredPractice questions={content.questions || []} />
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
          </div>
          <aside className="lesson-sidebar">
            <div className="panel">
              <h3>IN THIS LESSON</h3>
              <LessonNavigation
                lessonId={lesson.id}
                sections={content.sections}
              />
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
              <small>
                Saved locally as you type. No account or cloud sync.
              </small>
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
    </LessonRuntimeProvider>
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
