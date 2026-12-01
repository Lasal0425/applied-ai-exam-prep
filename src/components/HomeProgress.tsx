"use client";

import Link from "next/link";
import type { SectionSummary } from "@/lib/bank";
import { sectionScore, useProgress } from "@/lib/progress";

export default function HomeProgress({ items }: { items: SectionSummary[] }) {
  const progress = useProgress();
  return (
    <div className="weekgrid">
      {items.map((it) => {
        const s = sectionScore(progress.answers, it.answers);
        return (
          <Link key={it.id} href={it.href} className="weekcard">
            <span className="wc-label">{it.label}</span>
            <span className="wc-name">{it.name}</span>
            <span className="wc-meta">
              {it.count} questions · {s.done ? `${s.done} done, ${Math.round((s.right / s.done) * 100)}% correct` : "not started"}
            </span>
            <span className="bar"><i style={{ width: `${(s.done / s.total) * 100}%` }} /></span>
          </Link>
        );
      })}
    </div>
  );
}
