"use client";
import ReactMarkdown, { type Components } from "react-markdown";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";
import rehypeHighlight from "rehype-highlight";
import {
  memo,
  createContext,
  useContext,
  useMemo,
  useState,
  type ReactNode,
  isValidElement,
} from "react";
import type { CodeFence, InteractionBlock } from "@/lib/interactive-contract";
import {
  normalizeDisplayMath,
  protectMatrixAutolinks,
} from "@/lib/markdown-math";
import { InlineCode } from "./interactive/inline-code";
import { CodeWalkthrough } from "./interactive/code-walkthrough";
interface MarkdownContextValue {
  fences: CodeFence[];
  walkthroughs?: Extract<InteractionBlock, { kind: "codeWalkthrough" }>[];
  interactive?: ReactNode;
}
const MarkdownContext = createContext<MarkdownContextValue>({ fences: [] });
function textContent(node: ReactNode): string {
  if (typeof node === "string" || typeof node === "number") return String(node);
  if (Array.isArray(node)) return node.map(textContent).join("");
  if (isValidElement<{ children?: ReactNode }>(node))
    return textContent(node.props.children);
  return "";
}
function CodeBlock({ children }: { children?: ReactNode }) {
  const [copied, setCopied] = useState(false),
    [error, setError] = useState("");
  const text = textContent(children),
    child = isValidElement<{ className?: string }>(children)
      ? children.props.className || ""
      : "";
  return (
    <div className="code-wrap">
      <span className="code-language">
        {child.replace("language-", "") || "code"}
      </span>
      <button
        className="copy-code"
        onClick={async () => {
          try {
            await navigator.clipboard.writeText(text);
            setCopied(true);
          } catch {
            setError("Select code to copy.");
          }
        }}
      >
        {error || (copied ? "Copied" : "Copy code")}
      </button>
      <pre>{children}</pre>
    </div>
  );
}
function MarkdownPre({
  children,
  node,
}: {
  children?: ReactNode;
  node?: { position?: { start: { offset?: number } } };
}) {
  const { fences, walkthroughs } = useContext(MarkdownContext);
  const fence = fences.find((f) => f.offset === node?.position?.start.offset),
    walk = fence && walkthroughs?.find((w) => w.fenceIndex === fence.index);
  if (fence && ["python", "py", "sql"].includes(fence.language))
    return (
      <InlineCode
        id={"fence-" + fence.index}
        language={fence.language}
        source={fence.source}
        walkthrough={walk}
      >
        {children}
      </InlineCode>
    );
  return (
    <>
      <CodeBlock>{children}</CodeBlock>
      {fence && walk && (
        <CodeWalkthrough
          title={walk.title}
          source={fence.source}
          steps={walk.steps}
        />
      )}
    </>
  );
}
function MarkdownHeading({ children }: { children?: ReactNode }) {
  const { interactive } = useContext(MarkdownContext),
    text = textContent(children);
  return (
    <>
      <h2 id={text.toLowerCase().replaceAll(" ", "-")}>{children}</h2>
      {text === "Interactive visualization" ? interactive : null}
    </>
  );
}
// Stable component identities are essential: progress updates must not remount
// code cells, discard edits or clear an output after a completed run.
const components: Components = {
  pre: MarkdownPre,
  h2: MarkdownHeading,
  a: ({ href, children }) => (
    <a className="text-link" href={href} rel="noreferrer">
      {children}
    </a>
  ),
};
export const Markdown = memo(function Markdown({
  children,
  interactive,
  codeFences,
  walkthroughs,
}: {
  children: string;
  interactive?: ReactNode;
  codeFences?: CodeFence[];
  walkthroughs?: Extract<InteractionBlock, { kind: "codeWalkthrough" }>[];
}) {
  const normalized = useMemo(
    () => normalizeDisplayMath(children, codeFences),
    [children, codeFences],
  );
  const context = useMemo(
    () => ({ fences: normalized.fences, walkthroughs, interactive }),
    [normalized.fences, walkthroughs, interactive],
  );
  return (
    <MarkdownContext.Provider value={context}>
      <div className="prose">
        <ReactMarkdown
          remarkPlugins={[remarkGfm, remarkMath, protectMatrixAutolinks]}
          rehypePlugins={[rehypeKatex, rehypeHighlight]}
          components={components}
        >
          {normalized.source}
        </ReactMarkdown>
      </div>
    </MarkdownContext.Provider>
  );
});
