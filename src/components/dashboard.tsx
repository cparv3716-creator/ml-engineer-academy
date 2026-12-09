"use client";
import Link from "next/link";
import {
  FlaskConical,
  ArrowRight,
  ArrowUpRight,
  BookOpen,
  Check,
  Clock3,
  Code2,
  Flame,
  GraduationCap,
  Layers,
  Play,
  Route,
  Target,
  TrendingUp,
  CalendarDays,
  ChevronRight,
  Braces,
  Sparkles,
  ChartNoAxesCombined,
  CheckCheck,
} from "lucide-react";
import { useProgress } from "./providers";
import { lessons, curriculumCounts } from "@/lib/curriculum";
import { localDate, streak } from "@/lib/progress";
import { Button } from "./ui/button";
export function PageHeading({
  eyebrow,
  title,
  description,
  children,
}: {
  eyebrow?: string;
  title: string;
  description: string;
  children?: React.ReactNode;
}) {
  return (
    <div className="page-heading">
      <div>
        {eyebrow && <p className="eyebrow">{eyebrow}</p>}
        <h1>{title}</h1>
        <p>{description}</p>
      </div>
      {children}
    </div>
  );
}
export function Dashboard() {
  const { progress, update, ready } = useProgress();
  const total = lessons.length,
    done = progress.completed.filter((id) =>
      lessons.some((l) => l.id === id),
    ).length,
    pct = Math.round((done / total) * 100),
    next =
      lessons.find((l) => !progress.completed.includes(l.id)) || lessons[0];
  const today = localDate(),
    minutes = progress.sessions
      .filter((s) => s.date === today)
      .reduce((n, s) => n + s.minutes, 0),
    allMinutes = progress.sessions.reduce((n, s) => n + s.minutes, 0);
  const week = Array.from({ length: 7 }, (_, i) => {
    const date = new Date();
    date.setDate(date.getDate() - (6 - i));
    return {
      label: date.toLocaleDateString("en", { weekday: "short" }),
      minutes: progress.sessions
        .filter((s) => s.date === localDate(date))
        .reduce((n, s) => n + s.minutes, 0),
      date: localDate(date),
    };
  });
  return (
    <>
      <PageHeading
        eyebrow="YOUR LEARNING WORKSPACE"
        title="A little progress, every day."
        description="Welcome back. Let’s turn your curiosity into something you can build."
      >
        <Link href="/roadmap" className="button button-outline">
          <Route size={16} /> View roadmap <ArrowUpRight size={16} />
        </Link>
      </PageHeading>
      <div className="dashboard-layout">
        <div className="dashboard-main">
          <section className="continue-card">
            <div className="continue-content">
              <span className="pill mint">
                <span className="pulse-dot" /> YOUR NEXT CHAPTER
              </span>
              <h2>
                Build the foundations.
                <br />
                Unlock the possibilities.
              </h2>
              <p>
                Your path to machine learning engineering starts with one
                well-understood concept.
              </p>
              <div className="continue-meta">
                <span>
                  <GraduationCap size={15} /> ML Engineer learning path
                </span>
                <span>
                  <Clock3 size={14} /> {next.estimatedMinutes} min lesson
                </span>
              </div>
              <Link
                href={`/lessons/${next.slug}`}
                className="button button-dark"
              >
                {done ? "Continue learning" : "Start learning"}{" "}
                <ArrowRight size={16} />
              </Link>
              <span className="fixture-note">
                {curriculumCounts.published} published /{" "}
                {curriculumCounts.total} curriculum lessons
              </span>
            </div>
            <div className="orbit-art" aria-hidden="true">
              <div className="orbit orbit-one" />
              <div className="orbit orbit-two" />
              <div className="orbit orbit-three" />
              <span className="orbit-node node-python">
                <Braces size={24} />
              </span>
              <span className="orbit-node node-chart">
                <ChartNoAxesCombined size={23} />
              </span>
              <span className="orbit-node node-spark">
                <Sparkles size={20} />
              </span>
              <div className="core-cube">
                <Layers size={58} strokeWidth={1.2} />
              </div>
              <span className="art-cross cross-one">+</span>
              <span className="art-cross cross-two">+</span>
              <div className="art-caption">LEARN. EXPERIMENT. BUILD.</div>
            </div>
          </section>
          <div className="stat-grid">
            {[
              {
                title: "Lessons completed",
                value: ready ? String(done).padStart(2, "0") : "—",
                detail: `of ${total} available lessons`,
                icon: BookOpen,
                tone: "green",
              },
              {
                title: "Learning time",
                value: ready ? `${allMinutes}m` : "—",
                detail: "Across your study sessions",
                icon: Clock3,
                tone: "blue",
              },
              {
                title: "Current streak",
                value: ready ? `${streak(progress.sessions)} days` : "—",
                detail: "Keep your momentum going",
                icon: Flame,
                tone: "orange",
              },
              {
                title: "Overall progress",
                value: ready ? `${pct}%` : "—",
                detail: `${total - done} lessons to explore`,
                icon: TrendingUp,
                tone: "purple",
              },
            ].map((s) => (
              <div className="stat-card" key={s.title}>
                <div className="stat-top">
                  <span>{s.title}</span>
                  <span className={`stat-icon ${s.tone}`}>
                    <s.icon size={17} />
                  </span>
                </div>
                <strong>{s.value}</strong>
                <small>{s.detail}</small>
              </div>
            ))}
          </div>
          <section className="panel path-panel">
            <div className="section-heading">
              <div>
                <h2>Your learning path</h2>
                <p>A clear direction. One step at a time.</p>
              </div>
              <Link className="text-link" href="/roadmap">
                Full roadmap <ArrowUpRight size={15} />
              </Link>
            </div>
            <div className="path-overview">
              <span className="path-icon">
                <Route size={23} />
              </span>
              <div>
                <h3>Machine Learning Engineer</h3>
                <p>Foundations → Machine learning → Production</p>
              </div>
              <span className="pill neutral">LEARNING PATH</span>
            </div>
            <div className="path-progress">
              <div>
                <span>Published lesson progress</span>
                <strong>{pct}%</strong>
              </div>
              <progress
                value={done}
                max={total}
                aria-label="Sample curriculum progress"
              />
            </div>
            <div className="path-stages">
              {[
                "Python foundations",
                "Data & mathematics",
                "Machine learning",
                "Build & deploy",
              ].map((s, i) => (
                <Link
                  href={
                    i === 0
                      ? "/academy/python"
                      : i === 1
                        ? "/academy/mathematics"
                        : i === 2
                          ? "/academy/supervised"
                          : "/projects"
                  }
                  key={s}
                  className={i === 0 ? "current" : ""}
                >
                  <span>
                    {i === 0 ? (
                      <Play size={11} fill="currentColor" />
                    ) : (
                      String(i + 1).padStart(2, "0")
                    )}
                  </span>
                  <strong>{s}</strong>
                  <small>{i === 0 ? "Start here" : "Explore track"}</small>
                </Link>
              ))}
            </div>
          </section>
          <section>
            <div className="section-heading standalone">
              <div>
                <h2>Made for your next step</h2>
                <p>A little theory. A lot of hands-on discovery.</p>
              </div>
              <Link href="/academy" className="text-link">
                Browse academies <ArrowUpRight size={15} />
              </Link>
            </div>
            <div className="recommend-grid">
              {[
                {
                  title: "Python, with purpose",
                  desc: "Small programs. Strong foundations.",
                  href: "/academy/python",
                  tag: "FOUNDATIONS",
                  icon: Code2,
                  style: "python",
                },
                {
                  title: "See the math in motion",
                  desc: "Move a slider. Find your intuition.",
                  href: "/visualizations",
                  tag: "INTERACTIVE LAB",
                  icon: ChartNoAxesCombined,
                  style: "math",
                },
                {
                  title: "From data to discovery",
                  desc: "Bring a CSV. Ask better questions.",
                  href: "/datasets",
                  tag: "HANDS-ON",
                  icon: Layers,
                  style: "data",
                },
              ].map((c) => (
                <Link className="recommend-card" href={c.href} key={c.title}>
                  <div className={`recommend-art ${c.style}`}>
                    <c.icon size={35} strokeWidth={1.3} />
                    <span className="art-line" />
                    <span className="art-dots" />
                  </div>
                  <div className="recommend-body">
                    <span className="eyebrow">{c.tag}</span>
                    <h3>{c.title}</h3>
                    <p>{c.desc}</p>
                    <span className="card-arrow">
                      <ArrowUpRight size={17} />
                    </span>
                  </div>
                </Link>
              ))}
            </div>
          </section>
          <section className="panel path-panel">
            <div className="section-heading">
              <div>
                <h2>Build as you learn</h2>
                <p>Turn understanding into a project you can explain.</p>
              </div>
              <Link href="/projects" className="text-link">
                All projects <ArrowUpRight size={15} />
              </Link>
            </div>
            <div className="path-overview">
              <span className="path-icon">
                <Code2 size={22} />
              </span>
              <div>
                <h3>Delivery time predictor</h3>
                <p>Python · Regression · Evaluation</p>
              </div>
              <span className="pill neutral">
                {(progress.projects.delivery || []).length} / 5 MILESTONES
              </span>
            </div>
            <progress
              aria-label="Delivery time predictor milestone progress"
              value={(progress.projects.delivery || []).length}
              max={5}
            />
            <p className="muted" style={{ fontSize: 10, marginTop: 10 }}>
              Local checklist · Self-reported project progress
            </p>
          </section>
          <section className="panel activity-panel">
            <div className="section-heading">
              <div>
                <h2>Recent activity</h2>
                <p>Your effort, captured along the way.</p>
              </div>
              <Link className="text-link" href="/progress">
                View all <ArrowUpRight size={15} />
              </Link>
            </div>
            {progress.completed.length === 0 &&
            progress.sessions.length === 0 ? (
              <div className="activity-empty">
                <span className="stat-icon green">
                  <CheckCheck size={20} />
                </span>
                <div>
                  <h3>A fresh page, full of possibility.</h3>
                  <p>
                    Complete a lesson or record a study session to start your
                    story.
                  </p>
                </div>
                <ArrowUpRight size={18} />
              </div>
            ) : (
              <div>
                {progress.completed
                  .slice(-3)
                  .reverse()
                  .map((id) => (
                    <Link
                      className="activity-row"
                      key={id}
                      href={`/lessons/${id}`}
                    >
                      <Check size={17} />
                      <span>
                        Completed{" "}
                        {lessons.find((l) => l.id === id)?.title || id}
                      </span>
                      <ChevronRight size={16} />
                    </Link>
                  ))}
                {progress.sessions
                  .slice(-2)
                  .reverse()
                  .map((s, i) => (
                    <div className="activity-row" key={i}>
                      <Clock3 size={17} />
                      <span>Studied for {s.minutes} minutes</span>
                      <small>{s.date}</small>
                    </div>
                  ))}
              </div>
            )}
          </section>
        </div>
        <aside className="dashboard-side">
          <section className="panel daily-panel">
            <div className="side-title">
              <h2>Daily learning goal</h2>
              <Target size={18} />
            </div>
            <div
              className="goal-ring"
              style={
                {
                  "--goal": `${Math.min(minutes / progress.goal, 1) * 360}deg`,
                } as React.CSSProperties
              }
            >
              <div>
                <strong>
                  {minutes}
                  <small> / {progress.goal}</small>
                </strong>
                <span>minutes today</span>
              </div>
            </div>
            <p className="centered">
              {minutes >= progress.goal
                ? "Goal reached. Nice work today."
                : "Make a little room for learning."}
            </p>
            <div className="goal-actions">
              <label>
                Daily target
                <select
                  aria-label="Daily learning target"
                  value={progress.goal}
                  onChange={(e) =>
                    update((p) => ({ ...p, goal: Number(e.target.value) }))
                  }
                >
                  {[15, 30, 45, 60].map((n) => (
                    <option key={n} value={n}>
                      {n} minutes
                    </option>
                  ))}
                </select>
              </label>
              <Link href="/progress" className="text-link">
                Record a study session <ArrowRight size={14} />
              </Link>
            </div>
          </section>
          <section className="panel weekly-panel">
            <div className="side-title">
              <h2>This week</h2>
              <CalendarDays size={17} />
            </div>
            <p className="week-total">
              <strong>{week.reduce((n, d) => n + d.minutes, 0)}</strong> minutes
              invested in you
            </p>
            <div
              className="weekly-chart"
              aria-label="Study minutes over the last seven days"
            >
              {week.map((d) => (
                <div key={d.date} className={d.date === today ? "today" : ""}>
                  <div className="bar-track">
                    <div
                      style={{
                        height: `${Math.min((d.minutes / Math.max(60, ...week.map((x) => x.minutes))) * 100, 100)}%`,
                      }}
                      title={`${d.date}: ${d.minutes} minutes`}
                    />
                  </div>
                  <small>{d.label.slice(0, 1)}</small>
                </div>
              ))}
            </div>
            <div className="chart-key">
              <span /> Study time <small>Last 7 days</small>
            </div>
          </section>
          <section className="panel revision-panel">
            <div className="side-title">
              <h2>Keep it fresh</h2>
              <BookOpen size={17} />
            </div>
            <span className="revision-illustration">
              <BookOpen size={28} strokeWidth={1.4} />
              <span>↺</span>
            </span>
            <h3>
              Understanding gets better
              <br />
              with a second look.
            </h3>
            <p>
              {progress.completed.length
                ? `${progress.completed.length} completed lesson${progress.completed.length > 1 ? "s" : ""} ready to revisit.`
                : "Your revision queue will grow as you complete lessons."}
            </p>
            <Link className="button button-outline full-width" href="/revision">
              Open revision center <ArrowRight size={15} />
            </Link>
          </section>
          <div className="quote-card">
            <span>“</span>
            <p>
              What I cannot create,
              <br />I do not understand.
            </p>
            <small>RICHARD FEYNMAN</small>
          </div>
        </aside>
      </div>
    </>
  );
}
export function Landing() {
  return (
    <>
      <div className="landing-hero">
        <span className="pill mint">
          <Sparkles size={14} /> UNDERSTAND IT. BUILD IT. MAKE IT YOURS.
        </span>
        <h1>
          Become the engineer
          <br />
          behind the <em>intelligence.</em>
        </h1>
        <p>
          A thoughtful space to learn machine learning. Connect the theory,
          write real code, and build the intuition that stays with you.
        </p>
        <div className="landing-actions">
          <Button asChild>
            <Link href="/dashboard">
              Enter your workspace <ArrowRight size={17} />
            </Link>
          </Button>
          <Button asChild variant="outline">
            <Link href="/roadmap">Explore the roadmap</Link>
          </Button>
        </div>
        <div className="landing-proof">
          <span>
            <Check size={15} /> Interactive Python & SQL
          </span>
          <span>
            <Check size={15} /> Learn by experimenting
          </span>
          <span>
            <Check size={15} /> Progress stays on your device
          </span>
        </div>
        <div className="landing-code">
          <div>
            <span />
            <span />
            <span />
            <small>your_next_chapter.py</small>
          </div>
          <pre>
            <code>
              <span className="code-comment">
                # Curiosity is the only prerequisite.
              </span>
              {"\n"}from curiosity import possibility{"\n\n"}journey =
              possibility.begin(){"\n"}
              <span className="code-green">
                journey.learn().experiment().build()
              </span>
            </code>
          </pre>
        </div>
      </div>
      <div className="landing-features">
        {[
          {
            icon: BookOpen,
            title: "Go beyond the definition",
            desc: "Structured lessons connect intuition, mathematics, implementation and real applications.",
          },
          {
            icon: Code2,
            title: "Think with your hands",
            desc: "Run Python and SQL in your browser. Change the code, inspect the output, ask another question.",
          },
          {
            icon: FlaskConical,
            title: "Make the abstract tangible",
            desc: "Explore algorithms with interactive parameters and calculations you can inspect.",
          },
        ].map((f) => (
          <div className="panel" key={f.title}>
            <f.icon size={24} />
            <h2>{f.title}</h2>
            <p>{f.desc}</p>
          </div>
        ))}
      </div>
      <div className="notice">
        {curriculumCounts.published} published lessons across{" "}
        {curriculumCounts.tracks} tracks. Planned lessons are clearly marked.
        Remote services require identity integration.
      </div>
    </>
  );
}
