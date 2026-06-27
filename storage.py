type JobRow = {
  id: string;
  title: string;
  status: "queued" | "downloading" | "transcribing" | "analyzing" | "rendering" | "done" | "failed";
  progress: number;
};

const STATUS_STYLES: Record<string, string> = {
  queued: "bg-gray-500/20 text-gray-300",
  downloading: "bg-blue-500/20 text-blue-300",
  transcribing: "bg-indigo-500/20 text-indigo-300",
  analyzing: "bg-purple-500/20 text-purple-300",
  rendering: "bg-amber-500/20 text-amber-300",
  done: "bg-emerald-500/20 text-emerald-300",
  failed: "bg-red-500/20 text-red-300",
};

// Placeholder data -- replace with a fetch to GET /api/videos
const MOCK_JOBS: JobRow[] = [
  { id: "1", title: "Podcast Ep. 42 — Full Episode", status: "rendering", progress: 80 },
  { id: "2", title: "Keynote: Future of AI", status: "transcribing", progress: 35 },
  { id: "3", title: "Twitch VOD — Ranked Grind", status: "done", progress: 100 },
];

export default function DashboardHome() {
  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-semibold">Dashboard</h1>
        <p className="text-gray-400 text-sm mt-1">Track processing status across your videos.</p>
      </div>

      <div className="grid grid-cols-3 gap-4">
        {[
          { label: "Videos processed", value: "24" },
          { label: "Clips generated", value: "186" },
          { label: "Avg. viral score", value: "71" },
        ].map((stat) => (
          <div key={stat.label} className="rounded-xl border border-bg-border bg-bg-surface p-5">
            <p className="text-gray-400 text-xs">{stat.label}</p>
            <p className="text-3xl font-semibold mt-2">{stat.value}</p>
          </div>
        ))}
      </div>

      <div className="rounded-xl border border-bg-border bg-bg-surface">
        <div className="px-5 py-4 border-b border-bg-border">
          <h2 className="font-medium">Currently Processing</h2>
        </div>
        <div className="divide-y divide-bg-border">
          {MOCK_JOBS.map((job) => (
            <div key={job.id} className="flex items-center justify-between px-5 py-4">
              <div className="flex-1">
                <p className="text-sm font-medium">{job.title}</p>
                <div className="mt-2 h-1.5 w-full max-w-md rounded-full bg-white/5 overflow-hidden">
                  <div
                    className="h-full bg-accent rounded-full transition-all"
                    style={{ width: `${job.progress}%` }}
                  />
                </div>
              </div>
              <span
                className={`ml-4 text-xs px-2.5 py-1 rounded-full font-medium ${STATUS_STYLES[job.status]}`}
              >
                {job.status}
              </span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
