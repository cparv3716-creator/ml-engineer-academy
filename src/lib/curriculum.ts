import source from "../../content/curriculum/manifest.json";
import type { Manifest, Track, LessonMeta } from "./curriculum-types";
export type { Manifest, Track, LessonMeta } from "./curriculum-types";
const idPattern = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
const object = (v: unknown): v is Record<string, unknown> =>
  !!v && typeof v === "object" && !Array.isArray(v);
const text = (v: unknown): v is string =>
  typeof v === "string" && v.trim().length > 0;
const identifier = (v: unknown): v is string => text(v) && idPattern.test(v);
const integer = (v: unknown, min: number) =>
  typeof v === "number" && Number.isInteger(v) && v >= min;
function keys(value: Record<string, unknown>, allowed: string[]) {
  if (Object.keys(value).some((k) => !allowed.includes(k)))
    throw new Error("Unknown curriculum metadata field.");
}
export function adaptManifest(value: unknown): Manifest {
  if (
    !object(value) ||
    value.schemaVersion !== "1.0.0" ||
    !Array.isArray(value.tracks) ||
    value.tracks.length !== 18
  )
    throw new Error("Expected curriculum schema 1.0.0 with 18 tracks.");
  keys(value, ["schemaVersion", "tracks"]);
  const ids = new Set<string>(),
    slugs = new Set<string>(),
    paths = new Set<string>(),
    orders = new Set<number>(),
    all: LessonMeta[] = [];
  function unique(id: unknown) {
    if (!identifier(id) || ids.has(id))
      throw new Error("Invalid or duplicate curriculum ID.");
    ids.add(id);
  }
  for (const t of value.tracks) {
    if (
      !object(t) ||
      !text(t.title) ||
      !text(t.description) ||
      !integer(t.order, 0) ||
      !Array.isArray(t.modules) ||
      !t.modules.length
    )
      throw new Error("Invalid track metadata.");
    keys(t, ["id", "title", "description", "order", "modules"]);
    unique(t.id);
    if (orders.has(t.order as number))
      throw new Error("Duplicate track order.");
    orders.add(t.order as number);
    const moduleOrders = new Set<number>();
    for (const mod of t.modules) {
      if (
        !object(mod) ||
        !text(mod.title) ||
        !integer(mod.order, 1) ||
        !Array.isArray(mod.lessons) ||
        !mod.lessons.length
      )
        throw new Error("Invalid module metadata.");
      keys(mod, ["id", "title", "order", "lessons"]);
      unique(mod.id);
      if (moduleOrders.has(mod.order as number))
        throw new Error("Duplicate module order.");
      moduleOrders.add(mod.order as number);
      for (const l of mod.lessons) {
        if (
          !object(l) ||
          !text(l.title) ||
          !identifier(l.slug) ||
          !["beginner", "intermediate", "advanced"].includes(String(l.level)) ||
          !integer(l.estimatedMinutes, 10) ||
          (l.estimatedMinutes as number) > 480 ||
          !["planned", "draft", "published"].includes(String(l.status)) ||
          !Array.isArray(l.prerequisites) ||
          !l.prerequisites.every(identifier) ||
          new Set(l.prerequisites).size !== l.prerequisites.length ||
          !text(l.path) ||
          !/^lessons\/[a-z0-9-]+\/[a-z0-9-]+\.mdx$/.test(l.path) ||
          !Array.isArray(l.topics) ||
          !l.topics.length ||
          !l.topics.every(text)
        )
          throw new Error("Invalid lesson metadata.");
        keys(l, [
          "id",
          "title",
          "slug",
          "level",
          "estimatedMinutes",
          "status",
          "prerequisites",
          "path",
          "topics",
        ]);
        unique(l.id);
        if (slugs.has(l.slug) || paths.has(l.path))
          throw new Error("Duplicate lesson slug or content path.");
        slugs.add(l.slug);
        paths.add(l.path);
        if (l.path !== "lessons/" + t.id + "/" + l.id + ".mdx")
          throw new Error("Lesson path does not match its track and ID.");
        all.push(l as unknown as LessonMeta);
      }
    }
  }
  const index = new Map(all.map((l) => [l.id, l]));
  for (const l of all)
    for (const prerequisite of l.prerequisites)
      if (!index.has(prerequisite) || prerequisite === l.id)
        throw new Error("Unknown or self-referencing prerequisite.");
  const visiting = new Set<string>(),
    visited = new Set<string>();
  function visit(id: string) {
    if (visiting.has(id)) throw new Error("Cyclic lesson prerequisites.");
    if (visited.has(id)) return;
    visiting.add(id);
    for (const p of index.get(id)!.prerequisites) visit(p);
    visiting.delete(id);
    visited.add(id);
  }
  for (const l of all) visit(l.id);
  const m = value as unknown as Manifest;
  return {
    ...m,
    tracks: [...m.tracks]
      .sort((a, b) => a.order - b.order)
      .map((t) => ({
        ...t,
        modules: [...t.modules]
          .sort((a, b) => a.order - b.order)
          .map((mod) => ({
            ...mod,
            lessons: mod.lessons.map((l) => ({
              ...l,
              prerequisites: [...l.prerequisites],
              topics: [...l.topics],
            })),
          })),
      })),
  };
}
export const manifest = adaptManifest(source);
export const allLessons = manifest.tracks.flatMap((t) =>
  t.modules.flatMap((m) => m.lessons),
);
export const lessons = allLessons.filter((l) => l.status === "published");
export const curriculumCounts = {
  tracks: manifest.tracks.length,
  modules: manifest.tracks.reduce((n, t) => n + t.modules.length, 0),
  published: lessons.length,
  planned: allLessons.filter((l) => l.status === "planned").length,
  total: allLessons.length,
};
const group = (track: Track) =>
  track.order <= 4
    ? "Foundations"
    : track.order <= 11
      ? "Machine learning"
      : track.order <= 14
        ? "Specializations"
        : "Engineering";
export const catalog = manifest.tracks.map(
  (t) => [t.id, t.title, t.description, group(t)] as const,
);
export const legacyLessonIds: Readonly<Record<string, string>> = {
  "linear-regression": "supervised-simple-linear-regression",
};
export function canonicalLessonId(id: string) {
  return legacyLessonIds[id] || id;
}
export function findPublishedLesson(idOrSlug: string) {
  const id = canonicalLessonId(idOrSlug);
  return lessons.find((l) => l.id === id || l.slug === id);
}
