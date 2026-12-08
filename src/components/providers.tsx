"use client";
import {
  createContext,
  useContext,
  useEffect,
  useState,
  useCallback,
  useRef,
  type ReactNode,
} from "react";
import {
  emptyProgress,
  localProgressStorage,
  type Progress,
} from "@/lib/progress";
type Context = {
  progress: Progress;
  update: (fn: (p: Progress) => Progress) => void;
  ready: boolean;
  error: string;
  theme: string;
  toggleTheme: () => void;
};
const ProgressContext = createContext<Context | null>(null);
export function Providers({ children }: { children: ReactNode }) {
  const [progress, setProgress] = useState<Progress>(emptyProgress),
    [ready, setReady] = useState(false),
    [error, setError] = useState(""),
    [theme, setTheme] = useState("light");
  const current = useRef(progress),
    writable = useRef(true);
  useEffect(() => {
    let active = true;
    queueMicrotask(() => {
      if (!active) return;
      try {
        const loaded = localProgressStorage.load();
        current.current = loaded;
        setProgress(loaded);
        const t = localStorage.getItem("mlea.theme") || "light";
        setTheme(t);
        document.documentElement.dataset.theme = t;
      } catch {
        writable.current = false;
        setError(
          "Local storage could not be read. Changes will stay in memory to preserve the existing data. Export your work before leaving.",
        );
      }
      setReady(true);
    });
    return () => {
      active = false;
    };
  }, []);
  const update = useCallback((fn: (p: Progress) => Progress) => {
    const next = fn(current.current);
    current.current = next;
    setProgress(next);
    try {
      if (!writable.current) return;
      localProgressStorage.save(next);
      setError("");
    } catch {
      setError(
        "Changes are in memory only: browser storage is unavailable or full.",
      );
    }
  }, []);
  function toggleTheme() {
    const next = theme === "light" ? "dark" : "light";
    setTheme(next);
    document.documentElement.dataset.theme = next;
    try {
      localStorage.setItem("mlea.theme", next);
    } catch {
      setError("Theme could not be saved.");
    }
  }
  return (
    <ProgressContext.Provider
      value={{ progress, update, ready, error, theme, toggleTheme }}
    >
      {children}
    </ProgressContext.Provider>
  );
}
export function useProgress() {
  const c = useContext(ProgressContext);
  if (!c) throw new Error("Progress provider missing");
  return c;
}
