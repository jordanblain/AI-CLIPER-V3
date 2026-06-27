"use client";

import Link from "next/link";
import { LayoutDashboard, Upload, Library, Youtube, Settings } from "lucide-react";

const NAV_ITEMS = [
  { href: "/dashboard", label: "Dashboard", icon: LayoutDashboard },
  { href: "/dashboard/upload", label: "New Clip", icon: Upload },
  { href: "/dashboard/library", label: "Clip Library", icon: Library },
  { href: "/dashboard/youtube", label: "YouTube", icon: Youtube },
  { href: "/dashboard/settings", label: "Settings", icon: Settings },
];

export default function Sidebar() {
  return (
    <aside className="w-60 shrink-0 border-r border-bg-border bg-bg-surface min-h-screen px-4 py-6">
      <div className="px-2 mb-8 flex items-center gap-2">
        <div className="h-7 w-7 rounded-md bg-accent" />
        <span className="font-semibold text-lg">ClipAI</span>
      </div>
      <nav className="space-y-1">
        {NAV_ITEMS.map(({ href, label, icon: Icon }) => (
          <Link
            key={href}
            href={href}
            className="flex items-center gap-3 px-3 py-2 rounded-lg text-sm text-gray-300 hover:bg-white/5 hover:text-white transition-colors"
          >
            <Icon size={18} />
            {label}
          </Link>
        ))}
      </nav>
    </aside>
  );
}
