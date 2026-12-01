"use client";

export type PaletteItem = { n: number; state: string; current: boolean; flagged?: boolean };

export default function Palette({
  items,
  onGo,
  legend,
  title = "Questions",
}: {
  items: PaletteItem[];
  onGo: (index: number) => void;
  legend: [string, string][];
  title?: string;
}) {
  return (
    <div className="palette">
      <p className="pal-title">{title}</p>
      <div className="pal-grid">
        {items.map((it) => (
          <button
            key={it.n}
            className={`pal ${it.state} ${it.current ? "current" : ""} ${it.flagged ? "flagged" : ""}`}
            onClick={() => onGo(it.n - 1)}
            aria-label={`Question ${it.n}`}
            aria-current={it.current ? "step" : undefined}
          >
            {it.n}
          </button>
        ))}
      </div>
      <div className="pal-legend">
        {legend.map(([cls, text]) => (
          <span key={cls}><i className={`pal-dot ${cls}`} />{text}</span>
        ))}
      </div>
    </div>
  );
}
