import type { Metadata, Viewport } from "next";
import "./globals.css";
import { Analytics } from "@vercel/analytics/next";
import Shell from "@/components/Shell";
import { summaries } from "@/lib/bank";

export const metadata: Metadata = {
  title: { default: "Applied AI exam prep", template: "%s · Applied AI exam prep" },
  description: "Practice questions with explanations for the 6COSC020W Applied AI in-class test, by week, plus a timed mock paper.",
  // Same LR monogram as the portfolio: the SVG turns white on dark browser chrome, the PNG is the fallback.
  icons: {
    icon: [
      { url: "/icon.svg", type: "image/svg+xml", sizes: "any" },
      { url: "/icon.png", type: "image/png", sizes: "512x512" },
    ],
    apple: [{ url: "/apple-icon.png", sizes: "180x180", type: "image/png" }],
  },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: "#ffffff",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" data-theme="light" suppressHydrationWarning>
      <head>
        {/* apply the saved theme before first paint; white is the default */}
        <script
          dangerouslySetInnerHTML={{
            __html: `try{var t=localStorage.getItem("applied-ai-exam-prep:theme");if(t==="dark"||t==="light")document.documentElement.dataset.theme=t}catch(e){}`,
          }}
        />
      </head>
      <body>
        <Shell items={summaries()}>{children}</Shell>
        <Analytics />
      </body>
    </html>
  );
}
