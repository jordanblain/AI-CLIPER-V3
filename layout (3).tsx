import "./globals.css";
import type { ReactNode } from "react";

export const metadata = {
  title: "ClipAI — Turn long videos into viral shorts",
  description: "AI-powered short clip generator for TikTok, Shorts, and Reels.",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en" className="dark">
      <body className="min-h-screen bg-bg text-white antialiased">{children}</body>
    </html>
  );
}
