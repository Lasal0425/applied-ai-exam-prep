"use client";

import { useCallback, useEffect, useMemo, useState } from "react";
import type { Section } from "@/lib/bank";
import { resetMock, setMock, useProgress } from "@/lib/progress";
import QuestionCard from "./QuestionCard";
import Palette from "./Palette";

const LIMIT = 90 * 60; // seconds

export default function MockExam({ sec, figures, topics }: { sec: Section; figures: Record<string, string>; topics: Record<string, string> }) {
  const { mock } = useProgress();
  const qs = sec.questions;
  const totalMarks = qs.reduce((a, q) => a + q.marks, 0);
  const [i, setI] = useState(0);
  const [now, setNow] = useState(() => Date.now());
  const [confirm, setConfirm] = useState(false);
  const [onlyWrong, setOnlyWrong] = useState(false);
  const [confirmRetake, setConfirmRetake] = useState(false);

  const status = mock.submittedAt ? "done" : mock.startedAt ? "running" : "intro";
  const left = mock.startedAt ? Math.max(0, LIMIT - Math.floor((now - mock.startedAt) / 1000)) : LIMIT;

  const submit = useCallback(() => {
    setMock((m) => (m.submittedAt ? m : { ...m, submittedAt: Date.now() }));
    setConfirm(false);
    setI(0);
    window.scrollTo({ top: 0 });
  }, []);

  useEffect(() => {
    if (status !== "running") return;
    const t = setInterval(() => setNow(Date.now()), 1000);
    return () => clearInterval(t);
  }, [status]);

  useEffect(() => {
    if (status === "running" && left === 0) submit();
  }, [status, left, submit]);

  const go = useCallback(
    (n: number, list: number[]) => {
      const k = Math.min(list.length - 1, Math.max(0, n));
      setI(k);
      document.getElementById("qtop")?.scrollIntoView({ behavior: "smooth", block: "start" });
    },
    []
  );

  const results = useMemo(() => {
    let got = 0;
    const byTopic: Record<string, { got: number; of: number; n: number; right: number }> = {};
    for (const q of qs) {
      const t = q.topic ?? "other";
      byTopic[t] ??= { got: 0, of: 0, n: 0, right: 0 };
      byTopic[t].of += q.marks;
      byTopic[t].n += 1;
      if (mock.answers[q.id] === q.answer) {
        got += q.marks;
        byTopic[t].got += q.marks;
        byTopic[t].right += 1;
      }
    }
    return { got, byTopic };
  }, [qs, mock.answers]);

  // ---------- intro ----------
  if (status === "intro") {
    return (
      <div className="page">
        <header className="phead">
          <p className="eyebrow">Final test</p>
          <h1>Mock paper</h1>
          <p className="psub">{qs.length} new questions covering every week, {totalMarks} marks, 90 minutes. None of these questions appear in the weekly sets.</p>
        </header>
        <div className="introcard">
          <h2>Before you start</h2>
          <ul>
            <li>Treat it like the real Blackboard test: no notes, no slides, no AI help.</li>
            <li>The timer starts when you press Start and keeps running if you leave the page. At 0:00 the paper is submitted automatically.</li>
            <li>You will not see whether answers are right until you submit. Flag any question you want to come back to.</li>
            <li>After submitting you get your mark, a breakdown by week and a full explanation for every question.</li>
            <li>The pass mark for the test component is 30%. Aim for 70% or more.</li>
          </ul>
          <button className="btn primary big" onClick={() => setMock(() => ({ startedAt: Date.now(), answers: {}, flagged: [], submittedAt: null }))}>
            Start the 90-minute mock
          </button>
        </div>
      </div>
    );
  }

  // ---------- running ----------
  if (status === "running") {
    const q = qs[i];
    const answered = qs.filter((x) => mock.answers[x.id]).length;
    const flagged = mock.flagged.includes(q.id);
    const mm = String(Math.floor(left / 60)).padStart(2, "0");
    const ss = String(left % 60).padStart(2, "0");
    const all = qs.map((_, k) => k);
    return (
      <div className="page">
        <div className="exambar">
          <span className={`timer ${left < 600 ? "low" : ""}`} aria-label="Time left">{mm}:{ss}</span>
          <span className="examinfo">{answered}/{qs.length} answered{mock.flagged.length ? ` · ${mock.flagged.length} flagged` : ""}</span>
          <span className="grow" />
          {confirm ? (
            <span className="confirm">
              {answered < qs.length ? `${qs.length - answered} unanswered. Submit anyway?` : "Submit your paper?"}
              <button className="btn small primary" onClick={submit}>Submit</button>
              <button className="btn small ghost" onClick={() => setConfirm(false)}>Keep going</button>
            </span>
          ) : (
            <button className="btn primary" onClick={() => setConfirm(true)}>Submit paper</button>
          )}
        </div>

        <div className="work">
          <div className="work-main" id="qtop">
            <QuestionCard
              q={q}
              fig={q.fig ? figures[q.fig] : undefined}
              picked={mock.answers[q.id]}
              mode="exam"
              onPick={(k) => setMock((m) => ({ ...m, answers: { ...m.answers, [q.id]: k } }))}
              index={i + 1}
              total={qs.length}
            />
            <div className="qnav">
              <button className="btn ghost" onClick={() => go(i - 1, all)} disabled={i === 0}>← Previous</button>
              <button
                className={`btn ghost ${flagged ? "flagon" : ""}`}
                onClick={() => setMock((m) => ({ ...m, flagged: flagged ? m.flagged.filter((x) => x !== q.id) : [...m.flagged, q.id] }))}
              >
                {flagged ? "Unflag" : "Flag for review"}
              </button>
              {mock.answers[q.id] && (
                <button className="btn ghost" onClick={() => setMock((m) => { const a = { ...m.answers }; delete a[q.id]; return { ...m, answers: a }; })}>
                  Clear answer
                </button>
              )}
              <span className="grow" />
              {i < qs.length - 1 ? (
                <button className="btn primary" onClick={() => go(i + 1, all)}>Next →</button>
              ) : (
                <button className="btn primary" onClick={() => setConfirm(true)}>Finish</button>
              )}
            </div>
          </div>
          <aside className="work-side">
            <Palette
              items={qs.map((x, k) => ({ n: k + 1, state: mock.answers[x.id] ? "answered" : "todo", current: k === i, flagged: mock.flagged.includes(x.id) }))}
              onGo={(k) => go(k, all)}
              legend={[["answered", "Answered"], ["todo", "Not answered"], ["flaggedkey", "Flagged"]]}
            />
          </aside>
        </div>
      </div>
    );
  }

  // ---------- results ----------
  const pct = Math.round((results.got / totalMarks) * 100);
  const reviewList = qs.map((_, k) => k).filter((k) => !onlyWrong || mock.answers[qs[k].id] !== qs[k].answer);
  const pos = Math.min(i, Math.max(0, reviewList.length - 1));
  const rq = reviewList.length ? qs[reviewList[pos]] : null;
  const usedSecs = mock.startedAt && mock.submittedAt ? Math.min(LIMIT, Math.round((mock.submittedAt - mock.startedAt) / 1000)) : 0;

  return (
    <div className="page">
      <header className="phead">
        <p className="eyebrow">Mock paper · results</p>
        <h1>{results.got} / {totalMarks} marks ({pct}%)</h1>
        <p className="psub">
          {pct >= 70 ? "Excellent: you are ready." : pct >= 50 ? "A solid pass. Revise the weeks marked below, then retake." : pct >= 30 ? "Pass mark reached, but only just. Work through the weak weeks again." : "Below the 30% pass mark. Go back through the weekly questions first."}
          {" "}Time used: {Math.floor(usedSecs / 60)} min {usedSecs % 60} s.
        </p>
      </header>

      <div className="tablewrap">
        <table className="breakdown">
          <thead><tr><th>Week</th><th>Questions right</th><th>Marks</th><th></th></tr></thead>
          <tbody>
            {Object.entries(results.byTopic).sort(([a], [b]) => Number(a.slice(1)) - Number(b.slice(1))).map(([t, r]) => (
              <tr key={t}>
                <td className="tl">{topics[t] ?? t}</td>
                <td>{r.right}/{r.n}</td>
                <td>{r.got}/{r.of}</td>
                <td className="barcell"><span className="bar"><i className={r.got / r.of < 0.5 ? "weak" : ""} style={{ width: `${(r.got / r.of) * 100}%` }} /></span></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="reviewbar">
        <h2>Review every question</h2>
        <span className="grow" />
        <label className="toggle">
          <input type="checkbox" checked={onlyWrong} onChange={(e) => { setOnlyWrong(e.target.checked); setI(0); }} />
          Only wrong or unanswered
        </label>
        {confirmRetake ? (
          <span className="confirm">
            Clear this attempt?
            <button className="btn small danger" onClick={() => { resetMock(); setConfirmRetake(false); setI(0); }}>Retake</button>
            <button className="btn small ghost" onClick={() => setConfirmRetake(false)}>Cancel</button>
          </span>
        ) : (
          <button className="btn ghost" onClick={() => setConfirmRetake(true)}>Retake mock</button>
        )}
      </div>

      {rq ? (
        <div className="work">
          <div className="work-main" id="qtop">
            <QuestionCard
              q={rq}
              fig={rq.fig ? figures[rq.fig] : undefined}
              picked={mock.answers[rq.id]}
              mode="review"
              index={reviewList[pos] + 1}
              total={qs.length}
              topicLabel={rq.topic ? (topics[rq.topic] ?? "").split(" · ")[0] : undefined}
            />
            <div className="qnav">
              <button className="btn ghost" onClick={() => go(pos - 1, reviewList)} disabled={pos === 0}>← Previous</button>
              <span className="grow" />
              <button className="btn primary" onClick={() => go(pos + 1, reviewList)} disabled={pos >= reviewList.length - 1}>Next →</button>
            </div>
          </div>
          <aside className="work-side">
            <Palette
              items={reviewList.map((k, j) => ({
                n: k + 1,
                state: !mock.answers[qs[k].id] ? "todo" : mock.answers[qs[k].id] === qs[k].answer ? "ok" : "bad",
                current: j === pos,
              }))}
              onGo={(j) => {
                const idx = reviewList.indexOf(j);
                go(idx > -1 ? idx : 0, reviewList);
              }}
              legend={[["ok", "Correct"], ["bad", "Wrong"], ["todo", "Not answered"]]}
            />
          </aside>
        </div>
      ) : (
        <div className="donebox"><b>Everything correct.</b> Nothing to review.</div>
      )}
    </div>
  );
}
