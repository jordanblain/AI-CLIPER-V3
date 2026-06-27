"use client";

import { useState, useCallback } from "react";
import { UploadCloud, Link as LinkIcon } from "lucide-react";

export default function UploadPage() {
  const [mode, setMode] = useState<"file" | "youtube">("youtube");
  const [youtubeUrl, setYoutubeUrl] = useState("");
  const [ownershipAttested, setOwnershipAttested] = useState(false);
  const [dragging, setDragging] = useState(false);
  const [clipRange, setClipRange] = useState<[number, number]>([15, 60]);

  const onDrop = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setDragging(false);
    // TODO: get presigned URL from POST /api/videos/presign-upload, then PUT file directly
  }, []);

  const submitYoutube = async () => {
    if (!ownershipAttested) return;
    // TODO: POST /api/videos/youtube { url: youtubeUrl, ownership_attested: true, clip_length_min, clip_length_max }
  };

  return (
    <div className="max-w-2xl space-y-6">
      <div>
        <h1 className="text-2xl font-semibold">New Clip Project</h1>
        <p className="text-gray-400 text-sm mt-1">
          Paste a YouTube link or upload a video. We support videos over 1 hour long.
        </p>
      </div>

      <div className="flex gap-2 rounded-lg bg-bg-surface border border-bg-border p-1 w-fit">
        {(["youtube", "file"] as const).map((m) => (
          <button
            key={m}
            onClick={() => setMode(m)}
            className={`px-4 py-1.5 rounded-md text-sm font-medium transition-colors ${
              mode === m ? "bg-accent text-white" : "text-gray-400 hover:text-white"
            }`}
          >
            {m === "youtube" ? "YouTube Link" : "Upload File"}
          </button>
        ))}
      </div>

      {mode === "youtube" ? (
        <div className="rounded-xl border border-bg-border bg-bg-surface p-6 space-y-4">
          <div className="flex items-center gap-2 rounded-lg border border-bg-border bg-black/30 px-3 py-2.5">
            <LinkIcon size={16} className="text-gray-500" />
            <input
              value={youtubeUrl}
              onChange={(e) => setYoutubeUrl(e.target.value)}
              placeholder="https://youtube.com/watch?v=..."
              className="bg-transparent outline-none flex-1 text-sm placeholder:text-gray-500"
            />
          </div>
          <OwnershipCheckbox checked={ownershipAttested} onChange={setOwnershipAttested} />
          <ClipLengthControls range={clipRange} onChange={setClipRange} />
          <button
            onClick={submitYoutube}
            disabled={!youtubeUrl || !ownershipAttested}
            className="w-full rounded-lg bg-accent hover:bg-accent-hover disabled:opacity-40 disabled:cursor-not-allowed py-2.5 text-sm font-medium transition-colors"
          >
            Start Processing
          </button>
        </div>
      ) : (
        <div
          onDragOver={(e) => {
            e.preventDefault();
            setDragging(true);
          }}
          onDragLeave={() => setDragging(false)}
          onDrop={onDrop}
          className={`rounded-xl border-2 border-dashed p-12 text-center transition-colors ${
            dragging ? "border-accent bg-accent/5" : "border-bg-border bg-bg-surface"
          }`}
        >
          <UploadCloud className="mx-auto text-gray-500" size={36} />
          <p className="mt-3 text-sm text-gray-300">Drag and drop a video file, or click to browse</p>
          <p className="text-xs text-gray-500 mt-1">MP4, MOV, MKV — up to 5GB, no length limit</p>
          <input type="file" accept="video/*" className="hidden" id="file-input" />
          <div className="mt-4">
            <OwnershipCheckbox checked={ownershipAttested} onChange={setOwnershipAttested} />
          </div>
        </div>
      )}
    </div>
  );
}

function OwnershipCheckbox({
  checked,
  onChange,
}: {
  checked: boolean;
  onChange: (v: boolean) => void;
}) {
  return (
    <label className="flex items-start gap-2.5 text-xs text-gray-400">
      <input
        type="checkbox"
        checked={checked}
        onChange={(e) => onChange(e.target.checked)}
        className="mt-0.5 accent-accent"
      />
      I own this video or have explicit permission/rights to use and process it.
    </label>
  );
}

function ClipLengthControls({
  range,
  onChange,
}: {
  range: [number, number];
  onChange: (r: [number, number]) => void;
}) {
  return (
    <div className="flex items-center gap-4 text-xs text-gray-400">
      <span>Clip length:</span>
      <select
        value={range[0]}
        onChange={(e) => onChange([Number(e.target.value), range[1]])}
        className="bg-black/30 border border-bg-border rounded px-2 py-1"
      >
        {[15, 20, 30].map((v) => (
          <option key={v} value={v}>{v}s min</option>
        ))}
      </select>
      <select
        value={range[1]}
        onChange={(e) => onChange([range[0], Number(e.target.value)])}
        className="bg-black/30 border border-bg-border rounded px-2 py-1"
      >
        {[30, 45, 60].map((v) => (
          <option key={v} value={v}>{v}s max</option>
        ))}
      </select>
    </div>
  );
}
