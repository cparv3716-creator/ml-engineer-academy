export type LessonMedia =
  | { type: "image"; src: string; alt: string; caption?: string }
  | { type: "video"; src: string; title: string }
  | { type: "diagram"; title: string; steps: string[] };
export type LessonContentBlock =
  | { type: "markdown"; source: string }
  | { type: "MiniRegression" }
  | { type: "LessonMediaBlock"; media: LessonMedia };
export interface LessonContent {
  title: string;
  sections: string[];
  blocks: LessonContentBlock[];
}
export const trustedLessonComponents = [
  "MiniRegression",
  "LessonMediaBlock",
] as const;
