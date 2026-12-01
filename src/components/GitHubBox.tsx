import { REPO_URL, reportUrl } from "@/lib/repo";

const Mark = () => (
  <svg width="18" height="18" viewBox="0 0 16 16" aria-hidden="true" fill="currentColor">
    <path d="M8 0C3.58 0 0 3.58 0 8a8 8 0 0 0 5.47 7.59c.4.07.55-.17.55-.38v-1.34c-2.23.48-2.7-1.07-2.7-1.07-.36-.92-.89-1.17-.89-1.17-.73-.5.06-.49.06-.49.8.06 1.23.83 1.23.83.72 1.22 1.87.87 2.33.66.07-.52.28-.87.5-1.07-1.78-.2-3.65-.89-3.65-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.66 3.95.29.25.54.73.54 1.48v2.2c0 .21.15.46.55.38A8 8 0 0 0 16 8c0-4.42-3.58-8-8-8z" />
  </svg>
);

/** "Open source on GitHub" block used at the bottom of the menu and the home page. */
export default function GitHubBox({ compact = false }: { compact?: boolean }) {
  return (
    <div className={`ghbox ${compact ? "compact" : ""}`}>
      <a className="ghmain" href={REPO_URL} target="_blank" rel="noopener noreferrer">
        <Mark />
        <span>
          <b>Open source on GitHub</b>
          {!compact && <small>Anyone can fix a question, add new ones or improve the site.</small>}
        </span>
      </a>
      <div className="ghlinks">
        <a href={reportUrl()} target="_blank" rel="noopener noreferrer">Suggest a change</a>
        <a href={`${REPO_URL}/blob/main/CONTRIBUTING.md`} target="_blank" rel="noopener noreferrer">How to contribute</a>
        {!compact && <a href={`${REPO_URL}/issues`} target="_blank" rel="noopener noreferrer">Open issues</a>}
      </div>
    </div>
  );
}
