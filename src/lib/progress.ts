"use client";

import { useSyncExternalStore } from "react";

/** Everything a student does is kept in their own browser (localStorage). No server, no database. */
export type MockState = {
  startedAt: number | null;
  answers: Record<string, string>;
  flagged: string[];
  submittedAt: number | null;
};
export type Progress = {
  answers: Record<string, string>; // practice answers, question id -> option letter
  mock: MockState;
};

const KEY = "applied-ai-exam-prep:v1";
const EMPTY: Progress = {
  answers: {},
  mock: { startedAt: null, answers: {}, flagged: [], submittedAt: null },
};

let state: Progress = EMPTY;
let loaded = false;
const listeners = new Set<() => void>();

function load() {
  if (loaded || typeof window === "undefined") return;
  loaded = true;
  try {
    const raw = window.localStorage.getItem(KEY);
    if (raw) {
      const p = JSON.parse(raw);
      state = { answers: p.answers ?? {}, mock: { ...EMPTY.mock, ...(p.mock ?? {}) } };
    }
  } catch {
    state = EMPTY;
  }
}

function save() {
  try {
    window.localStorage.setItem(KEY, JSON.stringify(state));
  } catch {
    /* private mode or storage full: progress just won't persist */
  }
}

export function update(fn: (p: Progress) => Progress) {
  load();
  state = fn(state);
  save();
  listeners.forEach((l) => l());
}

function subscribe(l: () => void) {
  listeners.add(l);
  const onStorage = (e: StorageEvent) => {
    if (e.key === KEY) {
      loaded = false;
      load();
      l();
    }
  };
  window.addEventListener("storage", onStorage);
  return () => {
    listeners.delete(l);
    window.removeEventListener("storage", onStorage);
  };
}

function getSnapshot() {
  load();
  return state;
}

export function useProgress(): Progress {
  return useSyncExternalStore(subscribe, getSnapshot, () => EMPTY);
}

export function answerPractice(qid: string, k: string) {
  update((p) => (p.answers[qid] ? p : { ...p, answers: { ...p.answers, [qid]: k } }));
}

export function resetPractice(ids: string[]) {
  update((p) => {
    const answers = { ...p.answers };
    ids.forEach((id) => delete answers[id]);
    return { ...p, answers };
  });
}

export function setMock(fn: (m: MockState) => MockState) {
  update((p) => ({ ...p, mock: fn(p.mock) }));
}

export function resetMock() {
  update((p) => ({ ...p, mock: EMPTY.mock }));
}

export function sectionScore(answers: Record<string, string>, key: Record<string, string>) {
  let done = 0;
  let right = 0;
  for (const [id, a] of Object.entries(key)) {
    const mine = answers[id];
    if (mine) {
      done++;
      if (mine === a) right++;
    }
  }
  return { done, right, total: Object.keys(key).length };
}
