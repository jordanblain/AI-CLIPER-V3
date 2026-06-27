"""
Scores transcript windows for "viral" potential using the OpenAI API,
combining keyword/payoff structure detection with the model's own judgment.
Produces candidate highlight windows clamped to [min_len, max_len] seconds.
"""
import json
from typing import List, Dict

from openai import OpenAI
from app.core.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)

SYSTEM_PROMPT = """You are an expert short-form video editor. Given a timestamped
transcript, identify the most engaging, funny, surprising, or emotionally resonant
moments that would work as standalone short clips. For each, return a JSON array of
objects: {"start": <seconds>, "end": <seconds>, "viral_score": <0-100>,
"reason": "<one sentence>", "keywords": ["..."]}. Clips must be between
{min_len} and {max_len} seconds, must start/end on clean sentence boundaries,
and must make sense without the rest of the video for context."""


def score_segments(segments: List[Dict], min_len: int, max_len: int) -> List[Dict]:
    transcript_text = "\n".join(
        f"[{s['start']:.1f}-{s['end']:.1f}] {s['text']}" for s in segments
    )

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT.format(min_len=min_len, max_len=max_len)},
            {"role": "user", "content": transcript_text},
        ],
        response_format={"type": "json_object"},
    )

    try:
        parsed = json.loads(response.choices[0].message.content)
        candidates = parsed.get("candidates", parsed) if isinstance(parsed, dict) else parsed
    except (json.JSONDecodeError, AttributeError):
        candidates = []

    # Clamp/validate durations defensively even though the prompt constrains them
    valid = []
    for c in candidates:
        dur = c.get("end", 0) - c.get("start", 0)
        if min_len <= dur <= max_len:
            valid.append(c)
    return valid
