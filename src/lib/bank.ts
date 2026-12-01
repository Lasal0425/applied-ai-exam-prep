import raw from "@/data/bank.json";

export type Option = { k: string; html: string };
export type Link = { t: string; u: string };
export type Question = {
  id: string;
  n: number;
  type: "tf" | "mcq";
  marks: number;
  topic: string | null;
  text: string;
  fig: string | null;
  options: Option[];
  answer: string;
  exp: string;
  wrong: Option[];
  links: Link[];
};
export type Section = {
  id: string;
  title: string;
  sub: string;
  intro: string;
  keys: string[];
  reads: Link[];
  questions: Question[];
};
export type SectionSummary = {
  id: string;
  label: string;
  name: string;
  count: number;
  marks: number;
  href: string;
  answers: Record<string, string>;
};

const bank = raw as unknown as { sections: Section[]; figures: Record<string, string> };

export const sections = bank.sections;
export const weeks = sections.filter((s) => s.id !== "mock");
export const mock = sections.find((s) => s.id === "mock")!;

export function getSection(id: string) {
  return sections.find((s) => s.id === id);
}

/** Only the figures a section uses, so each page ships just what it needs. */
export function figuresFor(sec: Section) {
  const out: Record<string, string> = {};
  for (const q of sec.questions) if (q.fig) out[q.fig] = bank.figures[q.fig];
  return out;
}

export function splitTitle(title: string) {
  const [label, ...rest] = title.split(" · ");
  return { label, name: rest.join(" · ") || label };
}

export function summaries(): SectionSummary[] {
  return sections.map((s) => {
    const { label, name } = splitTitle(s.title);
    return {
      id: s.id,
      label: s.id === "mock" ? "Mock paper" : label,
      name: s.id === "mock" ? "All weeks · 90 minutes" : name,
      count: s.questions.length,
      marks: s.questions.reduce((a, q) => a + q.marks, 0),
      href: s.id === "mock" ? "/mock/" : `/week/${s.id}/`,
      answers: Object.fromEntries(s.questions.map((q) => [q.id, q.answer])),
    };
  });
}

export const topicNames: Record<string, string> = Object.fromEntries(
  weeks.map((w) => [w.id, w.title])
);
