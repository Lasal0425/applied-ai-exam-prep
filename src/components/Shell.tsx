"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import type { SectionSummary } from "@/lib/bank";
import { sectionScore, useProgress } from "@/lib/progress";
import ThemeToggle, { ThemeIcon } from "./ThemeToggle";
import GitHubBox from "./GitHubBox";

export default function Shell({ items, children }: { items: SectionSummary[]; children: React.ReactNode }) {
  const path = usePathname();
  const [open, setOpen] = useState(false);
  const progress = useProgress();

  useEffect(() => setOpen(false), [path]);

  const weekItems = items.filter((i) => i.id !== "mock");
  const mockItem = items.find((i) => i.id === "mock");
  const allKey = Object.assign({}, ...weekItems.map((i) => i.answers));
  const overall = sectionScore(progress.answers, allKey);

  return (
    <div className="shell">
      <header className="topbar">
        <button className="iconbtn" aria-label="Open menu" onClick={() => setOpen(true)}>
          <svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true">
            <path d="M3 6h18M3 12h18M3 18h18" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
          </svg>
        </button>
        <Link href="/" className="brand-sm">Applied AI exam prep</Link>
        <ThemeIcon />
      </header>

      <div className={`scrim ${open ? "show" : ""}`} onClick={() => setOpen(false)} />

      <nav className={`sidebar ${open ? "open" : ""}`} aria-label="Weeks">
        <div className="side-head">
          <Link href="/" className="brand">
            <span className="logo" aria-hidden="true">AI</span>
            <span>
              <b>Applied AI</b>
              <small>6COSC020W exam prep</small>
            </span>
          </Link>
          <button className="iconbtn closebtn" aria-label="Close menu" onClick={() => setOpen(false)}>
            <svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true">
              <path d="M6 6l12 12M18 6L6 18" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
            </svg>
          </button>
        </div>

        <ThemeToggle />

        <div className="overall">
          <div className="overall-row">
            <span>Weekly practice</span>
            <b>{overall.done}/{overall.total}</b>
          </div>
          <div className="bar"><i style={{ width: `${(overall.done / Math.max(1, overall.total)) * 100}%` }} /></div>
          <small>{overall.done ? `${Math.round((overall.right / overall.done) * 100)}% correct so far` : "Answer a question to start tracking"}</small>
        </div>

        <Link href="/" className={`navlink ${path === "/" ? "active" : ""}`}>
          <span className="nav-label">Home</span>
          <span className="nav-name">How to use, exam facts</span>
        </Link>

        <p className="nav-group">Weekly questions</p>
        {weekItems.map((it) => {
          const s = sectionScore(progress.answers, it.answers);
          const active = path.startsWith(it.href);
          return (
            <Link key={it.id} href={it.href} className={`navlink ${active ? "active" : ""}`}>
              <span className="nav-top">
                <span className="nav-label">{it.label}</span>
                <span className={`nav-count ${s.done === s.total ? "full" : ""}`}>{s.done}/{s.total}</span>
              </span>
              <span className="nav-name">{it.name}</span>
              <span className="bar thin"><i style={{ width: `${(s.done / s.total) * 100}%` }} /></span>
            </Link>
          );
        })}

        {mockItem && (
          <>
            <p className="nav-group">Final test</p>
            <Link href={mockItem.href} className={`navlink mocklink ${path.startsWith("/mock") ? "active" : ""}`}>
              <span className="nav-top">
                <span className="nav-label">Mock paper</span>
                <span className="nav-count">
                  {progress.mock.submittedAt ? "done" : progress.mock.startedAt ? "in progress" : `${mockItem.count} Q`}
                </span>
              </span>
              <span className="nav-name">{mockItem.count} new questions · {mockItem.marks} marks · 90 min</span>
            </Link>
          </>
        )}
        <GitHubBox compact />
        <p className="side-foot">Progress is saved in this browser only.</p>
      </nav>

      <main className="main">{children}</main>
    </div>
  );
}
