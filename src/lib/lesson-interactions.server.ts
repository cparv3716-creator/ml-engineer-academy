import "server-only";
import { readFile, readdir, realpath, stat } from "node:fs/promises";
import path from "node:path";
import katex from "katex";
import {
  validateInteractions,
  type CodeFence,
  type LessonQuestion,
} from "./interactive-contract";
import { backpropCompanion } from "./backprop-companion";
import { lessons } from "./curriculum";
let bank: Promise<LessonQuestion[]> | undefined;
async function questionBank() {
  if (!bank)
    bank = (async () => {
      const root = path.resolve("content/curriculum/quizzes"),
        result: LessonQuestion[] = [],
        ids = new Set<string>();
      for (const file of (await readdir(root)).sort()) {
        if (!/^[a-z0-9-]+\.json$/.test(file) || file.includes("examples"))
          continue;
        const data: unknown = JSON.parse(
          await readFile(path.join(root, file), "utf8"),
        );
        if (!Array.isArray(data)) continue;
        for (const q of data) {
          if (
            !q ||
            typeof q !== "object" ||
            ![
              "mcq",
              "output-prediction",
              "coding",
              "debugging",
              "mathematical",
            ].includes(q.type)
          )
            continue;
          if (
            ![
              "id",
              "lesson",
              "prompt",
              "answer",
              "explanation",
              "learningObjective",
            ].every((k) => typeof q[k] === "string" && q[k].trim()) ||
            ids.has(q.id)
          )
            throw Error("Malformed or duplicate authored question.");
          if (
            q.type === "mcq" &&
            (!Array.isArray(q.options) ||
              q.options.length < 2 ||
              !q.options.every((v: unknown) => typeof v === "string") ||
              !Number.isInteger(q.correctOption) ||
              q.correctOption < 0 ||
              q.correctOption >= q.options.length ||
              q.answer !== q.options[q.correctOption])
          )
            throw Error("Invalid authored MCQ.");
          ids.add(q.id);
          result.push({
            id: q.id,
            lesson: q.lesson,
            type: q.type,
            prompt: q.prompt,
            answer: q.answer,
            explanation: q.explanation,
            learningObjective: q.learningObjective,
            ...(q.type === "mcq"
              ? { options: q.options, correctOption: q.correctOption }
              : {}),
          });
        }
      }
      return result;
    })();
  return bank;
}
export async function publishedQuestionBank() {
  const ids = new Set(lessons.map((l) => l.id));
  return (await questionBank()).filter((q) => ids.has(q.lesson));
}
export async function resolveInteractiveResources(
  id: string,
  fences: CodeFence[],
) {
  if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(id))
    throw Error("Invalid interaction lesson ID.");
  let interactions,
    interactionSource: "curriculum" | "frontend-companion" | undefined;
  const root = path.resolve("content/curriculum/interactions"),
    file = path.join(root, id + ".json");
  try {
    const [base, target] = await Promise.all([realpath(root), realpath(file)]);
    if (path.dirname(target) !== base)
      throw Error("Interaction path escaped its root.");
    const info = await stat(target);
    if (!info.isFile() || info.size > 128 * 1024)
      throw Error("Invalid interaction file size.");
    interactions = validateInteractions(
      JSON.parse(await readFile(target, "utf8")),
      id,
      fences,
    );
    interactionSource = "curriculum";
  } catch (error) {
    if (!(
      error &&
      typeof error === "object" &&
      "code" in error &&
      error.code === "ENOENT"
    ))
      throw error;
  }
  if (!interactions && id === backpropCompanion.lessonId) {
    interactions = validateInteractions(backpropCompanion, id, fences);
    interactionSource = "frontend-companion";
  }
  for (const b of interactions?.blocks || [])
    if (b.kind === "derivation")
      for (const step of b.steps)
        katex.renderToString(step.latex, {
          throwOnError: true,
          trust: false,
          strict: "error",
        });
  return {
    interactions,
    interactionSource,
    questions: (await questionBank()).filter((q) => q.lesson === id),
  };
}
