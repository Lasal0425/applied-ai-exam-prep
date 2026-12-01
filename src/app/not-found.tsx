import Link from "next/link";

export default function NotFound() {
  return (
    <div className="page">
      <header className="phead">
        <h1>Page not found</h1>
        <p className="psub"><Link href="/">Go to the home page</Link> and pick a week from the menu.</p>
      </header>
    </div>
  );
}
