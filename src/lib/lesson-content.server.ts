import { normalizeDisplayMath, protectMatrixAutolinks } from "./markdown-math";
import "server-only";
import { readFile, realpath, stat } from "node:fs/promises";
import path from "node:path";
import { unified } from "unified";
import remarkParse from "remark-parse";
import remarkMdx from "remark-mdx";
import remarkMath from "remark-math";
import remarkGfm from "remark-gfm";
import { parseDocument } from "yaml";
import { lessons } from "./curriculum";
import type { CodeFence } from "./interactive-contract";
import { resolveInteractiveResources } from "./lesson-interactions.server";
import {
  trustedLessonComponents,
  type LessonContent,
  type LessonContentBlock,
  type LessonMedia,
} from "./lesson-content";

interface Node {
  type: string;
  name?: string;
  value?: string;
  url?: string;
  lang?: string;
  depth?: number;
  children?: Node[];
  attributes?: { type: string; name?: string; value?: unknown }[];
  position?: { start: { offset?: number }; end: { offset?: number } };
}
const parser = unified()
  .use(remarkParse)
  .use(remarkGfm)
  .use(remarkMath)
  .use(remarkMdx)
  .use(protectMatrixAutolinks);
export const approvedCodeLanguages = [
  "text",
  "plaintext",
  "python",
  "py",
  "sql",
  "javascript",
  "js",
  "typescript",
  "ts",
  "cpp",
  "c++",
  "java",
  "json",
  "yaml",
  "yml",
  "bash",
  "dockerfile",
  "sh",
  "shell",
  "console",
  "dockerfile",
] as const;
function safeUrl(value: string, image = false) {
  return (
    !/[\u0000-\u0020\\]/.test(value) &&
    !value.startsWith("//") &&
    (image
      ? value.startsWith("https://") || value.startsWith("/")
      : /^(https?:\/\/|\/|#)/.test(value) || !value.includes(":"))
  );
}
function contentText(node: Node): string {
  return node.value || node.children?.map(contentText).join("") || "";
}
function mediaBlock(node: Node): LessonContentBlock {
  if (!(trustedLessonComponents as readonly string[]).includes(node.name || ""))
    throw new Error("Unapproved MDX component.");
  if (node.children?.length)
    throw new Error("Trusted lesson components must be empty blocks.");
  const props: Record<string, string> = {};
  for (const attr of node.attributes || []) {
    if (
      attr.type !== "mdxJsxAttribute" ||
      !attr.name ||
      typeof attr.value !== "string" ||
      Object.hasOwn(props, attr.name)
    )
      throw new Error("Only unique literal MDX attributes are allowed.");
    props[attr.name] = attr.value;
  }
  if (node.name === "MiniRegression") {
    if (Object.keys(props).length)
      throw new Error("MiniRegression takes no MDX attributes.");
    return { type: "MiniRegression" };
  }
  const permitted: Record<string, string[]> = {
    image: ["type", "src", "alt", "caption"],
    video: ["type", "src", "title"],
    diagram: ["type", "title", "steps"],
  };
  if (
    !Object.hasOwn(permitted, props.type) ||
    Object.keys(props).some((k) => !permitted[props.type].includes(k))
  )
    throw new Error("Unapproved lesson media attributes.");
  let media: LessonMedia;
  if (props.type === "diagram") {
    const steps: unknown = JSON.parse(props.steps || "null");
    if (
      !props.title?.trim() ||
      !Array.isArray(steps) ||
      steps.length < 1 ||
      steps.length > 20 ||
      !steps.every((s) => typeof s === "string" && s.trim().length > 0)
    )
      throw new Error("Invalid diagram metadata.");
    media = { type: "diagram", title: props.title, steps };
  } else if (props.type === "image") {
    if (!props.alt?.trim() || !props.src || !safeUrl(props.src, true))
      throw new Error("Invalid lesson image.");
    media = {
      type: "image",
      src: props.src,
      alt: props.alt,
      ...(props.caption ? { caption: props.caption } : {}),
    };
  } else {
    if (!props.title?.trim() || !props.src)
      throw new Error("Invalid lesson video.");
    const url = new URL(props.src);
    if (
      url.protocol !== "https:" ||
      url.username ||
      url.password ||
      url.search ||
      url.hash ||
      !(
        (url.hostname === "www.youtube-nocookie.com" &&
          /^\/embed\/[\w-]+$/.test(url.pathname)) ||
        (url.hostname === "player.vimeo.com" &&
          /^\/video\/\d+$/.test(url.pathname))
      )
    )
      throw new Error("Unapproved lesson video origin.");
    media = { type: "video", src: props.src, title: props.title };
  }
  return { type: "LessonMediaBlock", media };
}
// Parse MDX as data. Never compile, evaluate, import, or execute authored JavaScript.
export function parseTrustedLesson(
  source: string,
  expectedId: string,
): LessonContent {
  const match = /^\uFEFF?---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/.exec(source);
  if (!match) throw new Error("Lesson frontmatter is required.");
  const doc = parseDocument(match[1], { uniqueKeys: true });
  if (doc.errors.length || doc.warnings.length)
    throw new Error("Invalid lesson frontmatter.");
  const meta = doc.toJS({ maxAliasCount: 0 });
  if (
    !meta ||
    typeof meta !== "object" ||
    Array.isArray(meta) ||
    meta.id !== expectedId ||
    meta.status !== "published" ||
    typeof meta.title !== "string" ||
    !meta.title.trim() ||
    Object.keys(meta).some((k) => !["id", "title", "status"].includes(k))
  )
    throw new Error(
      "Lesson frontmatter does not match the published manifest entry.",
    );
  const body = normalizeDisplayMath(source.slice(match[0].length)).source,
    tree = parser.runSync(parser.parse(body), {
      value: body,
    }) as unknown as Node;
  const components = new Map<Node, LessonContentBlock>(),
    sections: string[] = [];
  const fences: CodeFence[] = [];
  function validate(node: Node, parent?: Node) {
    if (node.type === "code")
      fences.push({
        index: fences.length,
        language: node.lang?.toLowerCase() || "text",
        source: node.value || "",
        offset: node.position?.start.offset || 0,
      });
    if (
      ["mdxjsEsm", "mdxFlowExpression", "mdxTextExpression", "html"].includes(
        node.type,
      )
    )
      throw new Error("Executable MDX and raw HTML are forbidden.");
    if (
      node.type === "mdxJsxFlowElement" ||
      node.type === "mdxJsxTextElement"
    ) {
      if (node.type !== "mdxJsxFlowElement" || parent !== tree)
        throw new Error("MDX components must be standalone top-level blocks.");
      components.set(node, mediaBlock(node));
      return;
    }
    if (
      node.type === "code" &&
      node.lang &&
      !(approvedCodeLanguages as readonly string[]).includes(
        node.lang.toLowerCase(),
      )
    )
      throw new Error("Unapproved code block language.");
    if (
      (node.type === "link" ||
        node.type === "definition" ||
        node.type === "image") &&
      node.url &&
      !safeUrl(node.url, node.type === "image")
    )
      throw new Error("Unsafe content URL.");
    if (node.type === "heading" && node.depth === 2)
      sections.push(contentText(node));
    for (const child of node.children || []) validate(child, node);
  }
  validate(tree);
  const blocks: LessonContentBlock[] = [];
  const markdown = (start: number, end: number): LessonContentBlock => ({
    type: "markdown",
    source: body.slice(start, end),
    fences: fences
      .filter((f) => f.offset >= start && f.offset < end)
      .map((f) => ({ ...f, offset: f.offset - start })),
  });
  let cursor = 0;
  for (const node of tree.children || []) {
    const block = components.get(node);
    if (!block) continue;
    const start = node.position?.start.offset,
      end = node.position?.end.offset;
    if (start === undefined || end === undefined)
      throw new Error("Missing component source positions.");
    if (body.slice(cursor, start).trim()) blocks.push(markdown(cursor, start));
    blocks.push(block);
    cursor = end;
  }
  if (body.slice(cursor).trim()) blocks.push(markdown(cursor, body.length));
  return { title: meta.title, sections, blocks, fences };
}
export function isContained(root: string, file: string) {
  const relative = path.relative(root, file);
  return (
    relative !== "" &&
    !path.isAbsolute(relative) &&
    relative !== ".." &&
    !relative.startsWith(".." + path.sep)
  );
}
export async function resolveLessonContent(
  lessonId: string,
): Promise<LessonContent | null> {
  if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(lessonId)) return null;
  const lesson = lessons.find((l) => l.id === lessonId);
  if (!lesson) return null;
  const root = path.resolve(process.cwd(), "content/curriculum/lessons");
  const requested = path.resolve(
    process.cwd(),
    "content/curriculum",
    lesson.path,
  );
  if (!isContained(root, requested))
    throw new Error("Lesson path escaped the curriculum directory.");
  try {
    const [realRoot, realFile] = await Promise.all([
      realpath(root),
      realpath(requested),
    ]);
    if (!isContained(realRoot, realFile))
      throw new Error("Lesson symlink escaped the curriculum directory.");
    const info = await stat(realFile);
    if (!info.isFile() || info.size > 1024 * 1024)
      throw new Error("Invalid or oversized lesson file.");
    const content = parseTrustedLesson(
      await readFile(realFile, "utf8"),
      lesson.id,
    );
    return {
      ...content,
      ...(await resolveInteractiveResources(lesson.id, content.fences || [])),
    };
  } catch (error) {
    if (
      error &&
      typeof error === "object" &&
      "code" in error &&
      error.code === "ENOENT"
    )
      return null;
    throw error;
  }
}
