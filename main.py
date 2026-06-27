import { Play, Download, Youtube as YoutubeIcon } from "lucide-react";

type Clip = {
  id: string;
  title: string;
  sourceVideo: string;
  duration: number;
  viralScore: number;
  thumbnail: string;
};

// Placeholder -- replace with GET /api/clips
const MOCK_CLIPS: Clip[] = [
  { id: "1", title: "\"That's the dumbest thing I've heard\"", sourceVideo: "Podcast Ep. 42", duration: 34, viralScore: 92, thumbnail: "" },
  { id: "2", title: "The moment everything clicked", sourceVideo: "Keynote: Future of AI", duration: 28, viralScore: 81, thumbnail: "" },
  { id: "3", title: "Clutch ace at match point", sourceVideo: "Twitch VOD — Ranked Grind", duration: 19, viralScore: 88, thumbnail: "" },
];

export default function LibraryPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold">Clip Library</h1>
        <p className="text-gray-400 text-sm mt-1">All your generated clips, ready to edit, export, or publish.</p>
      </div>

      <div className="grid grid-cols-3 gap-5">
        {MOCK_CLIPS.map((clip) => (
          <div key={clip.id} className="rounded-xl border border-bg-border bg-bg-surface overflow-hidden group">
            <div className="relative aspect-[9/16] bg-black/40 flex items-center justify-center">
              <Play className="text-gray-600" size={28} />
              <span className="absolute bottom-2 right-2 text-[10px] bg-black/70 px-1.5 py-0.5 rounded">
                {clip.duration}s
              </span>
              <span className="absolute top-2 left-2 text-[10px] bg-accent/90 px-1.5 py-0.5 rounded font-medium">
                {clip.viralScore} 🔥
              </span>
            </div>
            <div className="p-3 space-y-2">
              <p className="text-sm font-medium leading-snug line-clamp-2">{clip.title}</p>
              <p className="text-xs text-gray-500">{clip.sourceVideo}</p>
              <div className="flex gap-2 pt-1">
                <button className="flex-1 flex items-center justify-center gap-1.5 text-xs bg-white/5 hover:bg-white/10 rounded-md py-1.5 transition-colors">
                  <Download size={13} /> Export
                </button>
                <button className="flex-1 flex items-center justify-center gap-1.5 text-xs bg-white/5 hover:bg-white/10 rounded-md py-1.5 transition-colors">
                  <YoutubeIcon size={13} /> Publish
                </button>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
