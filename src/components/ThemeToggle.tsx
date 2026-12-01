"use client";

import { useEffect, useState } from "react";

type Theme = "light" | "dark";
const KEY = "applied-ai-exam-prep:theme";

function apply(t: Theme) {
  document.documentElement.dataset.theme = t;
  document.querySelector('meta[name="theme-color"]')?.setAttribute("content", t === "dark" ? "#111318" : "#ffffff");
}

export function useTheme(): [Theme, (t: Theme) => void] {
  const [theme, setTheme] = useState<Theme>("light");
  useEffect(() => {
    setTheme(document.documentElement.dataset.theme === "dark" ? "dark" : "light");
    const onStorage = (e: StorageEvent) => {
      if (e.key === KEY && (e.newValue === "light" || e.newValue === "dark")) {
        apply(e.newValue);
        setTheme(e.newValue);
      }
    };
    const onChange = (e: Event) => setTheme((e as CustomEvent<Theme>).detail);
    window.addEventListener("storage", onStorage);
    window.addEventListener("themechange", onChange);
    return () => {
      window.removeEventListener("storage", onStorage);
      window.removeEventListener("themechange", onChange);
    };
  }, []);
  const set = (t: Theme) => {
    apply(t);
    setTheme(t);
    try {
      localStorage.setItem(KEY, t);
    } catch {
      /* storage blocked: theme lasts for this visit only */
    }
    window.dispatchEvent(new CustomEvent("themechange", { detail: t }));
  };
  return [theme, set];
}

const Sun = () => (
  <svg width="15" height="15" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round">
    <circle cx="12" cy="12" r="4.5" />
    <path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8" />
  </svg>
);
const Moon = () => (
  <svg width="15" height="15" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="2" strokeLinejoin="round">
    <path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z" />
  </svg>
);

/** Two-button Light / Dark switch for the sidebar. */
export default function ThemeToggle() {
  const [theme, set] = useTheme();
  return (
    <div className="themeswitch" role="group" aria-label="Colour theme">
      <button type="button" aria-pressed={theme === "light"} onClick={() => set("light")}><Sun /> Light</button>
      <button type="button" aria-pressed={theme === "dark"} onClick={() => set("dark")}><Moon /> Dark</button>
    </div>
  );
}

/** Single icon button for the phone top bar. */
export function ThemeIcon() {
  const [theme, set] = useTheme();
  const next = theme === "dark" ? "light" : "dark";
  return (
    <button type="button" className="iconbtn themeicon" aria-label={`Switch to ${next} mode`} onClick={() => set(next)}>
      {theme === "dark" ? <Sun /> : <Moon />}
    </button>
  );
}
