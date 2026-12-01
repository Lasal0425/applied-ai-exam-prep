import Link from "next/link";
import { mock, summaries, weeks } from "@/lib/bank";
import HomeProgress from "@/components/HomeProgress";
import GitHubBox from "@/components/GitHubBox";

export default function Home() {
  const items = summaries();
  const totalQ = weeks.reduce((a, w) => a + w.questions.length, 0);
  return (
    <div className="page">
      <header className="hero">
        <p className="eyebrow">6COSC020W · Applied AI · in-class test revision</p>
        <h1>Practise every lecture, then sit the mock.</h1>
        <p className="lede">
          {totalQ} questions written from the Week 1–11 lecture slides, tutorials and the set textbook (Russell &amp; Norvig), plus a
          {" "}{mock.questions.length}-question mock paper with brand-new questions. Every answer explains the theory and why each
          wrong option is wrong. Diagram questions (game trees, the Romania map, convolutions) are drawn in.
        </p>
        <div className="cta">
          <Link className="btn primary big" href="/week/w1/">Start with Week 1</Link>
          <Link className="btn ghost big" href="/mock/">Go to the mock paper</Link>
        </div>
      </header>

      <section className="facts">
        <div><b>The test</b><span>50% of the module, pass mark 30%. Week 12, in your seminar, in person, 90 minutes on Blackboard.</span></div>
        <div><b>Format</b><span>Multiple choice, true/false and short answers covering everything up to Week 11. Worked problems carry 4–7 marks.</span></div>
        <div><b>How to use this</b><span>One week at a time: answer, read the explanation, redo the red ones a day later. Then sit the mock under time pressure.</span></div>
      </section>

      <h2 className="h2">Weeks</h2>
      <HomeProgress items={items.filter((i) => i.id !== "mock")} />

      <h2 className="h2" style={{ marginTop: 36 }}>Help improve it</h2>
      <GitHubBox />

      <p className="smallprint">
        Not official university material. Your answers are saved only in this browser. Notation: ¬ not, ∧ and, ∨ or, ⇒ implies,
        ⇔ if and only if, ∀ for all, ∃ there exists, ⊨ entails; b = branching factor, d = depth of shallowest solution,
        m = maximum depth. Keyboard: A–D (or T/F) to answer, ← → to move between questions.
      </p>
    </div>
  );
}
