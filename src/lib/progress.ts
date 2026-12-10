import { canonicalLessonId, legacyLessonIds } from "./curriculum";
export interface Progress {
  version: 1;
  completed: string[];
  bookmarks: string[];
  notes: Record<string, string>;
  scores: Record<string, number>;
  sessions: { date: string; minutes: number }[];
  goal: number;
  projects: Record<string, string[]>;
  revision: Record<string, string>;
  sectionViews?: Record<string, string[]>;
}
export const emptyProgress: Progress = {
  version: 1,
  completed: [],
  bookmarks: [],
  notes: {},
  scores: {},
  sessions: [],
  goal: 30,
  projects: {},
  revision: {},
};
export interface ProgressStorage {
  load(): Progress;
  save(value: Progress): void;
}
export function parseProgress(raw: string | null): Progress {
  if (!raw) return structuredClone(emptyProgress);
  const p = JSON.parse(raw) as Progress;
  if (
    p.version !== 1 ||
    !Array.isArray(p.completed) ||
    !p.completed.every((x) => typeof x === "string") ||
    !Array.isArray(p.bookmarks) ||
    !p.bookmarks.every((x) => typeof x === "string") ||
    !p.notes ||
    typeof p.notes !== "object" ||
    !Object.values(p.notes).every((x) => typeof x === "string") ||
    !p.scores ||
    !Object.values(p.scores).every(
      (x) => typeof x === "number" && x >= 0 && x <= 100,
    ) ||
    !Array.isArray(p.sessions) ||
    !p.sessions.every(
      (x) =>
        typeof x.date === "string" &&
        Number.isFinite(x.minutes) &&
        x.minutes >= 0,
    ) ||
    !Number.isFinite(p.goal) ||
    p.goal < 1 ||
    p.goal > 240 ||
    !p.projects ||
    !p.revision
  )
    throw new Error("Saved progress has an unsupported format.");
  const record = (v: unknown): v is Record<string, unknown> =>
    !!v && typeof v === "object" && !Array.isArray(v);
  if (
    p.sectionViews !== undefined &&
    (!record(p.sectionViews) ||
      !Object.values(p.sectionViews).every(
        (v) =>
          Array.isArray(v) &&
          v.length <= 100 &&
          v.every((s) => typeof s === "string" && s.length <= 300),
      ))
  )
    throw new Error("Saved section progress is malformed.");
  if (
    !record(p.notes) ||
    !record(p.scores) ||
    !record(p.projects) ||
    !record(p.revision) ||
    !Object.values(p.projects).every(
      (v) => Array.isArray(v) && v.every((x) => typeof x === "string"),
    ) ||
    !Object.values(p.revision).every(
      (v) => typeof v === "string" && /^\d{4}-\d{2}-\d{2}$/.test(v),
    ) ||
    !p.sessions.every((s) => /^\d{4}-\d{2}-\d{2}$/.test(s.date))
  )
    throw new Error("Saved progress contains invalid records.");
  return p;
}
export const localProgressStorage: ProgressStorage = {
  load: () =>
    reconcileCurriculumProgress(
      parseProgress(localStorage.getItem("mlea.progress.v1")),
    ),
  save: (p) => localStorage.setItem("mlea.progress.v1", JSON.stringify(p)),
};
export function reconcileCurriculumProgress(progress: Progress): Progress {
  const p = structuredClone(progress);
  p.completed = [...new Set(p.completed.map(canonicalLessonId))];
  p.bookmarks = [...new Set(p.bookmarks.map(canonicalLessonId))];
  for (const [oldId, newId] of Object.entries(legacyLessonIds)) {
    if (Object.hasOwn(p.notes, oldId) && !Object.hasOwn(p.notes, newId))
      p.notes[newId] = p.notes[oldId];
    if (Object.hasOwn(p.revision, oldId) && !Object.hasOwn(p.revision, newId))
      p.revision[newId] = p.revision[oldId];
  }
  return p;
}
export function localDate(d = new Date()) {
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}
export function streak(sessions: Progress["sessions"], now = new Date()) {
  const days = new Set(
    sessions.filter((s) => s.minutes > 0).map((s) => s.date),
  );
  const d = new Date(now);
  let n = 0;
  if (!days.has(localDate(d))) d.setDate(d.getDate() - 1);
  while (days.has(localDate(d))) {
    n++;
    d.setDate(d.getDate() - 1);
  }
  return n;
}
