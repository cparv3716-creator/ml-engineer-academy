"use client";
import { useEffect, useRef } from "react";
import type { LessonContent } from "@/lib/lesson-content";
import { MathDerivation } from "./math-derivation";
import { RegisteredExperiment, ExperimentExplorer } from "./experiments";
import { KnowledgeCheck } from "./knowledge-check";
import { useProgress } from "../providers";
export function EmbeddedInteractions({
  content,
  lessonId,
}: {
  content: LessonContent;
  lessonId: string;
}) {
  return (
    <section id="embedded-learning">
      <h2>Interactive learning</h2>
      {content.interactionSource === "frontend-companion" && (
        <p className="runtime-note">
          Frontend-authored companion to this published lesson. Curriculum
          sidecars take precedence when supplied; these explanations are not a
          runtime debugger.
        </p>
      )}
      {content.interactions?.blocks.map((b) =>
        b.kind === "derivation" ? (
          <MathDerivation key={b.id} title={b.title} steps={b.steps} />
        ) : b.kind === "experiment" ? (
          <RegisteredExperiment
            key={b.id}
            title={b.title}
            preset={b.preset}
            instructions={b.instructions}
          />
        ) : b.kind === "knowledgeCheck" ? (
          <KnowledgeCheck
            key={b.id}
            id={`${lessonId}:${b.id}`}
            prompt={b.prompt}
            options={b.options}
            correctIndex={b.correctIndex}
            explanation={b.explanation}
          />
        ) : null,
      )}
      <ExperimentExplorer />
    </section>
  );
}
export const sectionId = (title: string) =>
  title.toLowerCase().replaceAll(" ", "-");
const stages = [
  ["Objectives", "learning-objectives"],
  ["Theory", "detailed-theory"],
  ["Mathematics", "mathematical-formulation"],
  ["Implementation", "python-implementation-from-scratch"],
  ["Experiments", "embedded-learning"],
  ["Practice", "interactive-practice"],
  ["Revision", "revision-summary"],
];
export function LearningStages({
  lessonId,
  sections,
}: {
  lessonId: string;
  sections: string[];
}) {
  const { progress } = useProgress(),
    viewed = progress.sectionViews?.[lessonId] || [];
  const available = stages.filter(
    ([, id]) =>
      ["embedded-learning", "interactive-practice"].includes(id) ||
      sections.some((s) => sectionId(s) === id),
  );
  return (
    <div className="learning-stage-strip">
      <nav className="lesson-stage-nav" aria-label="Learning stages">
        {available.map(([label, id]) => (
          <a key={id} href={"#" + id}>
            {label}
          </a>
        ))}
      </nav>
      <small>
        {
          viewed.filter((id) => sections.some((s) => sectionId(s) === id))
            .length
        }{" "}
        / {sections.length} sections viewed · saved on this device
      </small>
    </div>
  );
}
export function LessonNavigation({
  lessonId,
  sections,
}: {
  lessonId: string;
  sections: string[];
}) {
  const { progress, update, ready } = useProgress(),
    seen = useRef(new Set<string>());
  const viewed = progress.sectionViews?.[lessonId] || [];
  useEffect(() => {
    if (!ready || typeof IntersectionObserver === "undefined") return;
    seen.current = new Set(progress.sectionViews?.[lessonId] || []);
    const observer = new IntersectionObserver(
      (entries) => {
        const ids = entries
          .filter((e) => e.isIntersecting)
          .map((e) => e.target.id)
          .filter((id) => !seen.current.has(id));
        if (!ids.length) return;
        ids.forEach((id) => seen.current.add(id));
        update((p) => ({
          ...p,
          sectionViews: {
            ...p.sectionViews,
            [lessonId]: [
              ...new Set([...(p.sectionViews?.[lessonId] || []), ...ids]),
            ],
          },
        }));
      },
      { rootMargin: "0px 0px -35% 0px", threshold: 0 },
    );
    sections.forEach((s) => {
      const node = document.getElementById(sectionId(s));
      if (node) observer.observe(node);
    });
    return () => observer.disconnect();
  }, [lessonId, sections, ready, update, progress.sectionViews]); // Persisted data hydrates before observation; no runtime starts here.
  return (
    <div>
      <p>
        {
          viewed.filter((id) => sections.some((s) => sectionId(s) === id))
            .length
        }{" "}
        / {sections.length} sections viewed · local reading progress
      </p>
      <nav aria-label="Lesson sections">
        {sections.map((s) => (
          <a key={s} href={"#" + sectionId(s)}>
            {viewed.includes(sectionId(s)) ? "✓ " : ""}
            {s}
          </a>
        ))}
      </nav>
    </div>
  );
}
