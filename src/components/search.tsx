"use client";
import { useEffect, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { Search, X, ArrowUpRight } from "lucide-react";
import { catalog, lessons } from "@/lib/curriculum";
import { labNames } from "@/lib/labs";
export const searchItems = [
  ...lessons.map((l) => ({
    title: l.title,
    kind: "Lesson",
    href: `/lessons/${l.slug}`,
    terms:
      l.id === "supervised-simple-linear-regression"
        ? "regression mse mathematics formula"
        : l.topics.join(" "),
  })),
  ...catalog.map((c) => ({
    title: c[1],
    kind: "Academy",
    href: `/academy/${c[0]}`,
    terms: c[2],
  })),
  ...labNames.map((t) => ({
    title: t,
    kind: "Interactive lab",
    href: `/visualizations?lab=${encodeURIComponent(t)}`,
    terms: "algorithm mathematics formula",
  })),
  {
    title: "NumPy array & Pandas DataFrame",
    kind: "Library reference",
    href: "/knowledge",
    terms: "python functions libraries",
  },
  {
    title: "Delivery time predictor",
    kind: "Project",
    href: "/projects",
    terms: "regression deployment",
  },
  {
    title: "ML interview practice",
    kind: "Interview questions",
    href: "/interview",
    terms: "overfitting leakage evaluation",
  },
];
export function SearchDialog({ close }: { close: () => void }) {
  const [query, setQuery] = useState(""),
    [index, setIndex] = useState(0);
  const router = useRouter();
  const ref = useRef<HTMLDivElement>(null);
  const results = searchItems
    .filter((i) =>
      `${i.title} ${i.kind} ${i.terms}`
        .toLowerCase()
        .includes(query.toLowerCase()),
    )
    .slice(0, 8);
  useEffect(() => {
    const previous = document.activeElement as HTMLElement;
    ref.current?.querySelector("input")?.focus();
    return () => previous?.focus();
  }, []);
  return (
    <div className="modal-overlay" onClick={close}>
      <div
        className="search-dialog"
        role="dialog"
        aria-modal="true"
        aria-label="Search academy"
        ref={ref}
        onClick={(e) => e.stopPropagation()}
        onKeyDown={(e) => {
          if (e.key === "Escape") close();
          if (e.key === "ArrowDown") {
            e.preventDefault();
            setIndex((i) => Math.min(i + 1, results.length - 1));
          }
          if (e.key === "ArrowUp") {
            e.preventDefault();
            setIndex((i) => Math.max(i - 1, 0));
          }
          if (e.key === "Enter" && results[index]) {
            router.push(results[index].href);
            close();
          }
          if (e.key === "Tab") {
            const nodes =
              ref.current?.querySelectorAll<HTMLElement>("input,button");
            if (nodes?.length) {
              if (e.shiftKey && document.activeElement === nodes[0]) {
                e.preventDefault();
                nodes[nodes.length - 1].focus();
              } else if (
                !e.shiftKey &&
                document.activeElement === nodes[nodes.length - 1]
              ) {
                e.preventDefault();
                nodes[0].focus();
              }
            }
          }
        }}
      >
        <div className="search-input">
          <Search size={20} />
          <input
            aria-label="Search topics and lessons"
            placeholder="What do you want to learn?"
            value={query}
            onChange={(e) => {
              setQuery(e.target.value);
              setIndex(0);
            }}
          />
          <button
            className="icon-button"
            aria-label="Close search"
            onClick={close}
          >
            <X size={18} />
          </button>
        </div>
        <p className="eyebrow search-caption">
          {query ? "SEARCH RESULTS" : "EXPLORE THE ACADEMY"}
        </p>
        <div role="listbox" aria-label="Search results">
          {results.map((r, i) => (
            <button
              key={r.title}
              role="option"
              aria-selected={index === i}
              className={`search-result ${index === i ? "selected" : ""}`}
              onMouseEnter={() => setIndex(i)}
              onClick={() => {
                router.push(r.href);
                close();
              }}
            >
              <span>
                <strong>{r.title}</strong>
                <small>{r.kind}</small>
              </span>
              <ArrowUpRight size={17} />
            </button>
          ))}
        </div>
        {!results.length && (
          <p className="empty">No results. Try “Python” or “regression”.</p>
        )}
        <footer>
          ↑ ↓ to navigate <span>↵ to open · esc to close</span>
        </footer>
      </div>
    </div>
  );
}
