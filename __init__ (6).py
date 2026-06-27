"""
Builds .ass subtitle files for FFmpeg's `ass` filter, supporting multiple
animated caption styles (word-by-word pop, karaoke highlight, bold center).
"""
from pathlib import Path

STYLE_PRESETS = {
    "default": {"font": "Inter", "size": 64, "color": "&H00FFFFFF", "outline": 3, "animation": "fade"},
    "bold_center": {"font": "Montserrat", "size": 72, "color": "&H0000D7FF", "outline": 4, "animation": "pop"},
    "karaoke": {"font": "Poppins", "size": 60, "color": "&H0000FF00", "outline": 3, "animation": "karaoke"},
}


def build_ass_captions(clip_path: str, style: str = "default") -> str:
    preset = STYLE_PRESETS.get(style, STYLE_PRESETS["default"])
    ass_path = clip_path.replace(".mp4", ".ass")

    # NOTE: this should pull the clip's word-level transcript slice (with
    # start/end timestamps) and emit one styled \k karaoke or fade-in event
    # per word/short phrase. Skeleton header below; event generation TODO.
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineWidth, Alignment
Style: Default,{preset['font']},{preset['size']},{preset['color']},{preset['outline']},2

[Events]
Format: Layer, Start, End, Style, Text
"""
    Path(ass_path).write_text(header)
    return ass_path
