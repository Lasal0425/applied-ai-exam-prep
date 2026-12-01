export const REPO_URL = "https://github.com/Lasal0425/applied-ai-exam-prep";

/** Opens a new GitHub issue pre-filled with which question it is about. */
export function reportUrl(qid?: string, preview?: string) {
  const title = qid ? `Problem with question ${qid}` : "Suggestion";
  const body = qid
    ? `**Question:** ${qid}${preview ? `\n> ${preview}` : ""}\n\n**What is wrong or unclear?**\n\n\n**What should it say instead? (a slide or textbook page helps)**\n`
    : "**What would you like added or changed?**\n";
  const q = new URLSearchParams({ title, body, labels: qid ? "question" : "suggestion" });
  return `${REPO_URL}/issues/new?${q.toString()}`;
}
