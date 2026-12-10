"use client";
import { useState } from "react";
import type { LessonQuestion } from "@/lib/interactive-contract";
import { lessons } from "@/lib/curriculum";
import { AuthoredPractice } from "./knowledge-check";
import { LessonRuntimeProvider } from "./lesson-runtime";
import { PageHeading } from "../dashboard";
export function AssessmentBrowser({
  questions,
}: {
  questions: LessonQuestion[];
}) {
  const eligible = lessons.filter((l) =>
      questions.some((q) => q.lesson === l.id),
    ),
    [id, setId] = useState(eligible[0]?.id || "");
  return (
    <>
      <PageHeading
        eyebrow="CURRICULUM PRACTICE"
        title="Make the knowledge stick."
        description="Authored questions, worked solutions and transparent local practice tracking."
      />
      <label>
        Lesson
        <select
          aria-label="Assessment lesson"
          value={id}
          onChange={(e) => setId(e.target.value)}
        >
          {eligible.map((l) => (
            <option value={l.id} key={l.id}>
              {l.title}
            </option>
          ))}
        </select>
      </label>
      <p>
        {questions.length} authored items across {eligible.length} published
        lessons. One lesson loads into the active practice view at a time.
      </p>
      <LessonRuntimeProvider key={id}>
        <AuthoredPractice
          questions={questions.filter((q) => q.lesson === id)}
        />
      </LessonRuntimeProvider>
    </>
  );
}
