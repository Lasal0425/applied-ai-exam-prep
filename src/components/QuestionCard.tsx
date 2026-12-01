"use client";

import type { Question } from "@/lib/bank";
import { reportUrl } from "@/lib/repo";

type Mode = "practice" | "exam" | "review";

export default function QuestionCard({
  q,
  fig,
  picked,
  mode,
  onPick,
  index,
  total,
  topicLabel,
}: {
  q: Question;
  fig?: string;
  picked?: string;
  mode: Mode;
  onPick?: (k: string) => void;
  index: number;
  total: number;
  topicLabel?: string;
}) {
  const revealed = mode === "review" || (mode === "practice" && !!picked);
  const correct = picked === q.answer;
  const answerOpt = q.options.find((o) => o.k === q.answer)!;

  return (
    <article className="qcard" aria-live="polite">
      <div className="qmeta">
        <span className="qnum">Question {index} <span className="of">of {total}</span></span>
        <span className="chip">{q.type === "tf" ? "True / False" : "Multiple choice"}</span>
        <span className="chip">{q.marks} mark{q.marks === 1 ? "" : "s"}</span>
        {topicLabel && <span className="chip soft">{topicLabel}</span>}
      </div>

      <div className="qtext" dangerouslySetInnerHTML={{ __html: q.text }} />

      {fig && <figure className="fig" dangerouslySetInnerHTML={{ __html: fig }} />}

      <div className="opts" role="radiogroup" aria-label="Answer options">
        {q.options.map((o) => {
          let cls = "opt";
          if (revealed) {
            if (o.k === q.answer) cls += " right";
            else if (o.k === picked) cls += " wrong";
            else cls += " dim";
          } else if (o.k === picked) cls += " chosen";
          return (
            <button
              key={o.k}
              type="button"
              role="radio"
              aria-checked={o.k === picked}
              className={cls}
              disabled={mode === "review" || (mode === "practice" && !!picked)}
              onClick={() => onPick?.(o.k)}
            >
              <span className="letter">{q.type === "tf" ? (o.k === "A" ? "T" : "F") : o.k}</span>
              <span className="otext" dangerouslySetInnerHTML={{ __html: o.html }} />
              {revealed && o.k === q.answer && <span className="tag ok">Correct answer</span>}
              {revealed && o.k === picked && o.k !== q.answer && <span className="tag bad">Your answer</span>}
            </button>
          );
        })}
      </div>

      {mode === "practice" && !picked && (
        <p className="hint">Choose an answer to see the explanation. Keys: {q.type === "tf" ? "T / F" : "A–D"} to answer, ← → to move.</p>
      )}

      {revealed && (
        <section className={`explain ${picked ? (correct ? "is-ok" : "is-bad") : ""}`}>
          <h3>
            {picked ? (correct ? "Correct" : "Not quite") : "Not answered"}
            <span> · the answer is {q.type === "tf" ? stripTags(answerOpt.html) : `${q.answer}`}</span>
          </h3>
          <div className="exp" dangerouslySetInnerHTML={{ __html: q.exp }} />
          {q.wrong.length > 0 && (
            <>
              <h4>Why the other options are wrong</h4>
              <ul className="wronglist">
                {q.wrong.map((w) => (
                  <li key={w.k}>
                    <b>{w.k}.</b> <span dangerouslySetInnerHTML={{ __html: w.html }} />
                  </li>
                ))}
              </ul>
            </>
          )}
          {q.links.length > 0 && (
            <p className="learn">
              Learn more:{" "}
              {q.links.map((l, i) => (
                <span key={l.u}>
                  {i > 0 && " · "}
                  <a href={l.u} target="_blank" rel="noopener noreferrer">{l.t}</a>
                </span>
              ))}
            </p>
          )}
          <p className="report">
            <a href={reportUrl(q.id, stripTags(q.text).slice(0, 140))} target="_blank" rel="noopener noreferrer">
              Report a problem with this question
            </a>
          </p>
        </section>
      )}
    </article>
  );
}

function stripTags(s: string) {
  return s.replace(/<[^>]+>/g, "");
}
