"""
Wraps OpenAI's Whisper for word-level timestamped transcription. Swap in
the hosted Whisper API instead of local `whisper` if you want to avoid
running GPU workers yourself.
"""
from typing import List, Dict


def transcribe(local_path: str, model: str = "base") -> List[Dict]:
    """
    Returns segments like:
    [{"start": 0.0, "end": 4.2, "text": "...", "speaker": None,
      "words": [{"w": "hello", "start": 0.0, "end": 0.3}, ...]}]
    """
    import whisper  # openai-whisper package

    loaded = whisper.load_model(model)
    result = loaded.transcribe(local_path, word_timestamps=True)

    segments = []
    for seg in result.get("segments", []):
        segments.append({
            "start": seg["start"],
            "end": seg["end"],
            "text": seg["text"].strip(),
            "speaker": None,  # diarization handled separately, see services/diarization.py (TODO)
            "words": [
                {"w": w["word"].strip(), "start": w["start"], "end": w["end"]}
                for w in seg.get("words", [])
            ],
        })
    return segments
