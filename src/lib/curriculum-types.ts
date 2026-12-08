export interface LessonMeta {
  id: string;
  title: string;
  slug: string;
  level: "beginner" | "intermediate" | "advanced";
  estimatedMinutes: number;
  status: "published" | "planned" | "draft";
  prerequisites: string[];
  path: string;
  topics: string[];
}
export interface CurriculumModule {
  id: string;
  title: string;
  order: number;
  lessons: LessonMeta[];
}
export interface Track {
  id: string;
  title: string;
  description: string;
  order: number;
  modules: CurriculumModule[];
}
export interface Manifest {
  schemaVersion: "1.0.0";
  tracks: Track[];
}
