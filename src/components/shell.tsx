"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState, useRef } from "react";
import {
  LayoutDashboard,
  Route,
  Code2,
  FlaskConical,
  Database,
  FolderKanban,
  BookOpen,
  GraduationCap,
  Search,
  Sun,
  Moon,
  Menu,
  X,
  ArrowUpRight,
  ChevronsUpDown,
  Command,
  ChartNoAxesCombined,
  BrainCircuit,
  Layers,
  Bookmark,
  MessageSquare,
  PanelLeftClose,
} from "lucide-react";
import { useProgress } from "./providers";
import { SearchDialog } from "./search";
const groups = [
  {
    label: "WORKSPACE",
    items: [
      ["Dashboard", "/dashboard", LayoutDashboard],
      ["Learning roadmap", "/roadmap", Route],
      ["My progress", "/progress", ChartNoAxesCombined],
    ],
  },
  {
    label: "LEARN & BUILD",
    items: [
      ["Academies", "/academy", GraduationCap],
      ["Coding studio", "/studio", Code2],
      ["Python notebook", "/notebook", BookOpen],
      ["Visualization lab", "/visualizations", FlaskConical],
      ["Dataset explorer", "/datasets", Database],
      ["Projects", "/projects", FolderKanban],
    ],
  },
  {
    label: "YOUR TOOLKIT",
    items: [
      ["Assessments", "/assessments", Layers],
      ["Revision center", "/revision", Bookmark],
      ["Interview prep", "/interview", BrainCircuit],
      ["Knowledge base", "/knowledge", BookOpen],
      ["AI tutor", "/tutor", MessageSquare],
    ],
  },
] as const;
export function Shell({ children }: { children: React.ReactNode }) {
  const path = usePathname(),
    [search, setSearch] = useState(false),
    [open, setOpen] = useState(false);
  const { theme, toggleTheme, error, ready } = useProgress();
  const sidebar = useRef<HTMLElement>(null);
  useEffect(() => {
    if (!open) return;
    const previous = document.activeElement as HTMLElement;
    const overflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    sidebar.current?.querySelector<HTMLElement>("a")?.focus();
    return () => {
      document.body.style.overflow = overflow;
      previous?.focus();
    };
  }, [open]);
  useEffect(() => {
    function key(e: KeyboardEvent) {
      if ((e.metaKey || e.ctrlKey) && e.key === "k") {
        e.preventDefault();
        setSearch((s) => !s);
      }
      if (e.key === "Escape") setOpen(false);
    }
    window.addEventListener("keydown", key);
    return () => window.removeEventListener("keydown", key);
  }, []);
  return (
    <>
      <a className="skip-link" href="#main">
        Skip to content
      </a>
      {open && (
        <button
          className="sidebar-overlay"
          aria-label="Close navigation"
          onClick={() => setOpen(false)}
        />
      )}
      <aside
        ref={sidebar}
        className={`sidebar ${open ? "open" : ""}`}
        onKeyDown={(e) => {
          if (!open || e.key !== "Tab") return;
          const items =
            sidebar.current?.querySelectorAll<HTMLElement>("a,button,summary");
          if (!items?.length) return;
          if (e.shiftKey && document.activeElement === items[0]) {
            e.preventDefault();
            items[items.length - 1].focus();
          } else if (
            !e.shiftKey &&
            document.activeElement === items[items.length - 1]
          ) {
            e.preventDefault();
            items[0].focus();
          }
        }}
      >
        <button
          className="icon-button mobile-menu sidebar-close"
          aria-label="Close navigation"
          onClick={() => setOpen(false)}
        >
          <X size={17} />
        </button>
        <Link className="brand" href="/">
          <span className="brand-mark">
            <Layers size={24} />
          </span>
          <span>
            ml<span className="brand-light">academy</span>
            <small>ENGINEER YOUR NEXT CHAPTER</small>
          </span>
        </Link>
        <Link className="workspace-switch" href="/dashboard">
          <span className="workspace-icon">M</span>
          <span>
            Personal workspace<small>Local learning profile</small>
          </span>
          <ChevronsUpDown size={14} />
        </Link>
        <nav aria-label="Main navigation">
          {groups.map((g) => (
            <div className="nav-group" key={g.label}>
              <p>{g.label}</p>
              {g.items.map(([title, href, Icon]) => (
                <Link
                  onClick={() => setOpen(false)}
                  key={href}
                  href={href}
                  className={`nav-item ${path === href || path.startsWith(href + "/") ? "active" : ""}`}
                  aria-current={path === href ? "page" : undefined}
                >
                  <Icon size={18} />
                  <span>{title}</span>
                  {title === "AI tutor" && <small className="soon">SOON</small>}
                  {title === "Dashboard" && path === "/dashboard" && (
                    <span className="active-dot" />
                  )}
                </Link>
              ))}
            </div>
          ))}
          <details className="nav-disclosure">
            <summary>Playgrounds</summary>
            <Link
              className="nav-item"
              href="/python-playground"
              onClick={() => setOpen(false)}
            >
              Python playground
            </Link>
            <Link
              className="nav-item"
              href="/sql-playground"
              onClick={() => setOpen(false)}
            >
              SQL playground
            </Link>
          </details>
        </nav>
        <div className="sidebar-bottom">
          <div className="journey-card">
            <span className="tiny-icon">
              <FlaskConical size={16} />
            </span>
            <strong>Small steps. Real progress.</strong>
            <p>Your next breakthrough starts with one lesson.</p>
            <Link href="/roadmap">
              Explore your path <ArrowUpRight size={15} />
            </Link>
          </div>
          <div className="profile">
            <span className="avatar">Y</span>
            <span>
              Your learning space<small>Saved on this device</small>
            </span>
            <button
              className="icon-button"
              aria-label="Toggle color theme"
              onClick={toggleTheme}
            >
              {theme === "light" ? <Moon size={17} /> : <Sun size={17} />}
            </button>
          </div>
        </div>
      </aside>
      <div className="workspace" inert={open ? true : undefined}>
        <header className="topbar">
          <div className="breadcrumb">
            <button
              className="icon-button mobile-menu"
              aria-label="Open navigation"
              aria-expanded={open}
              onClick={() => setOpen(!open)}
            >
              {open ? <X size={20} /> : <Menu size={20} />}
            </button>
            <PanelLeftClose size={17} className="desktop-only" />
            <span className="breadcrumb-divider" />
            <span>Workspace</span>
            <span className="muted">/</span>
            <strong>
              {path.startsWith("/lessons")
                ? "Lesson"
                : path === "/studio"
                  ? "Coding studio"
                  : path === "/academy"
                    ? "Academies"
                    : path
                        .split("/")
                        .filter(Boolean)
                        .pop()
                        ?.replaceAll("-", " ") || "Welcome"}
            </strong>
          </div>
          <div className="topbar-actions">
            <button
              className="search-trigger"
              aria-label="Search academy"
              disabled={!ready}
              onClick={() => setSearch(true)}
            >
              <Search size={16} />
              <span>Search anything...</span>
              <kbd>
                <Command size={11} /> K
              </kbd>
            </button>
            <span className="local-badge">
              <span />
              Local workspace
            </span>
            <button
              className="icon-button theme-top"
              onClick={toggleTheme}
              aria-label="Toggle color theme"
            >
              {theme === "light" ? <Moon size={18} /> : <Sun size={18} />}
            </button>
            <Link
              className="avatar avatar-small"
              href="/progress"
              aria-label="View progress"
            >
              Y
            </Link>
          </div>
        </header>
        <main id="main" tabIndex={-1}>
          {error && (
            <div role="alert" className="notice danger">
              {error}
            </div>
          )}
          {children}
        </main>
        <footer className="app-footer">
          <span>Built for the way engineers learn.</span>
          <span>
            ML Engineer Academy <span className="muted">/</span> Frontend
            preview · Local persistence
          </span>
        </footer>
      </div>
      {search && <SearchDialog close={() => setSearch(false)} />}
    </>
  );
}
