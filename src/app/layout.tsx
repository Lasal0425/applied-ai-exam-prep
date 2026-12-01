import type { Metadata, Viewport } from "next";
import "./globals.css";
import Shell from "@/components/Shell";
import { summaries } from "@/lib/bank";

export const metadata: Metadata = {
  title: { default: "Applied AI exam prep", template: "%s · Applied AI exam prep" },
  description: "Practice questions with explanations for the 6COSC020W Applied AI in-class test, by week, plus a timed mock paper.",
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#ffffff" },
    { media: "(prefers-color-scheme: dark)", color: "#111318" },
  ],
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <Shell items={summaries()}>{children}</Shell>
      </body>
    </html>
  );
}
