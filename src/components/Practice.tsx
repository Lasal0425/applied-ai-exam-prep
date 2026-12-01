"use client";

import { useCallback, useEffect, useState } from "react";
import type { Section } from "@/lib/bank";
import { answerPractice, resetPractice, useProgress } from "@/lib/progress";
import QuestionCard from "./QuestionCard";
import Palette from "./Palette";

export default function Practice({ sec, figures, label, name }: { sec: Section; figures: Record<string, string>; label: string; name: string }) {
  const progress = useProgress();
  const qs = sec.questions;
  const [i, setI] = useState(0);
  const [confirmReset, setConfirmReset] = useState(false);

  // deep link: /week/w2/#q12
  useEffect(() => {
    const m = window.location.hash.match(/^#q(\d+)$/);
    if (m) setI(Math.min(qs.length - 1, Math.max(0, Number(m[1]) - 1)));
  }, [qs.length]);

  const go = useCallback(
    (n: number) => {
      const k = Math.min(qs.length - 1, Math.max(0, n));
      setI(k);
      history.replaceState(null, "", `#q${k + 1}`);
      document.getElementById("qtop")?.scrollIntoView({ behavior: "smooth", block: "start" });
    },
    [qs.length]
  );

  const q = qs[i];
  const picked = progress.answers[q.id];

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      const t = e.target as HTMLElement;
      if (t && (t.tagName === "INPUT" || t.tagName === "TEXTAREA")) return;
      const key = e.key.toUpperCase();
      if (e.key === "ArrowRight") go(i + 1);
      else if (e.key === "ArrowLeft") go(i - 1);
      else if (!picked) {
        const map: Record<string, string> = q.type === "tf" ? { T: "A", F: "B", "1": "A", "2": "B" } : { "1": "A", "2": "B", "3": "C", "4": "D" };
        const k = map[key] ?? (q.type === "mcq" && "ABCD".includes(key) && key.length === 1 ? key : undefined);
        if (k && q.options.some((o) => o.k === k)) answerPractice(q.id, k);
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [i, picked, q, go]);

  const done = qs.filter((x) => progress.answers[x.id]).length;
  const right = qs.filter((x) => progress.answers[x.id] === x.answer).length;
  const nextUnanswered = qs.findIndex((x, k) => k > i && !progress.answers[x.id]);
  const firstUnanswered = qs.findIndex((x) => !progress.answers[x.id]);

  return (
    <div className="page">
      <header className="phead">
        <p className="eyebrow">{label}</p>
        <h1>{name}</h1>
        <p className="psub">{sec.sub}</p>
        <div className="stats">
          <span><b>{qs.length}</b> questions</span>
          <span><b>{done}</b> answered</span>
          <span><b>{done ? Math.round((right / done) * 100) : 0}%</b> correct</span>
          {confirmReset ? (
            <span className="confirm">
              Clear your answers for this week?
              <button className="btn small danger" onClick={() => { resetPractice(qs.map((x) => x.id)); setConfirmReset(false); go(0); }}>Clear</button>
              <button className="btn small ghost" onClick={() => setConfirmReset(false)}>Cancel</button>
            </span>
          ) : (
            <button className="btn small ghost" onClick={() => setConfirmReset(true)} disabled={!done}>Reset week</button>
          )}
        </div>
      </header>

      <details className="theory">
        <summary>Key theory for this week <span>read this first</span></summary>
        <ul>
          {sec.keys.map((k, n) => <li key={n} dangerouslySetInnerHTML={{ __html: k }} />)}
        </ul>
        {sec.reads.length > 0 && (
          <div className="reads">
            <b>Watch / read</b>
            <ul>
              {sec.reads.map((r) => (
                <li key={r.u}><a href={r.u} target="_blank" rel="noopener noreferrer">{r.t}</a></li>
              ))}
            </ul>
          </div>
        )}
      </details>

      <div className="work">
        <div className="work-main" id="qtop">
          <QuestionCard
            q={q}
            fig={q.fig ? figures[q.fig] : undefined}
            picked={picked}
            mode="practice"
            onPick={(k) => answerPractice(q.id, k)}
            index={i + 1}
            total={qs.length}
          />
          <div className="qnav">
            <button className="btn ghost" onClick={() => go(i - 1)} disabled={i === 0}>← Previous</button>
            <span className="grow" />
            {nextUnanswered > -1 && nextUnanswered !== i + 1 && (
              <button className="btn ghost" onClick={() => go(nextUnanswered)}>Next unanswered</button>
            )}
            {i < qs.length - 1 ? (
              <button className="btn primary" onClick={() => go(i + 1)}>Next →</button>
            ) : (
              <button className="btn primary" onClick={() => go(firstUnanswered > -1 ? firstUnanswered : 0)}>
                {firstUnanswered > -1 ? "Go to first unanswered" : "Back to question 1"}
              </button>
            )}
          </div>
          {done === qs.length && (
            <div className="donebox">
              <b>Week complete: {right}/{qs.length} correct ({Math.round((right / qs.length) * 100)}%).</b>{" "}
              {right < qs.length ? "Red numbers in the question grid are the ones to redo tomorrow." : "Perfect score."}
            </div>
          )}
        </div>

        <aside className="work-side">
          <Palette
            items={qs.map((x, k) => ({
              n: k + 1,
              state: !progress.answers[x.id] ? "todo" : progress.answers[x.id] === x.answer ? "ok" : "bad",
              current: k === i,
            }))}
            onGo={go}
            legend={[["ok", "Correct"], ["bad", "Wrong"], ["todo", "Not answered"]]}
          />
        </aside>
      </div>
    </div>
  );
}
