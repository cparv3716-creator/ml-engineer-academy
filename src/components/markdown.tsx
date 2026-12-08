"use client";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";
import rehypeHighlight from "rehype-highlight";
import { useState, type ReactNode, isValidElement } from "react";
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
  const text = textContent(children);
  const child = isValidElement<{ className?: string }>(children)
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
            setTimeout(() => setCopied(false), 2000);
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
export function Markdown({
  children,
  interactive,
}: {
  children: string;
  interactive?: ReactNode;
}) {
  return (
    <div className="prose">
      <ReactMarkdown
        remarkPlugins={[remarkGfm, remarkMath]}
        rehypePlugins={[rehypeKatex, rehypeHighlight]}
        components={{
          h2: ({ children }) => (
            <>
              <h2 id={textContent(children).toLowerCase().replaceAll(" ", "-")}>
                {children}
              </h2>
              {textContent(children) === "Interactive visualization"
                ? interactive
                : null}
            </>
          ),
          pre: ({ children }) => <CodeBlock>{children}</CodeBlock>,
          a: ({ href, children }) => (
            <a className="text-link" href={href} rel="noreferrer">
              {children}
            </a>
          ),
        }}
      >
        {children}
      </ReactMarkdown>
    </div>
  );
}
