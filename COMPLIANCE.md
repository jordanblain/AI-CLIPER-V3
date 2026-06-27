from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.api.auth import get_current_user
from app.workers.queue import enqueue_job

router = APIRouter()


class CreateClipRequest(BaseModel):
    video_id: str
    highlight_id: str | None = None
    start_seconds: float
    end_seconds: float
    aspect_ratio: str = "9:16"
    caption_style: str = "default"
    remove_silence: bool = False


class TrimClipRequest(BaseModel):
    start_seconds: float
    end_seconds: float
    caption_style: str | None = None


@router.get("/{video_id}/candidates")
async def list_candidates(video_id: str, user=Depends(get_current_user)):
    """AI-detected highlight candidates with viral_score, ready to turn into clips."""
    # TODO: query `highlight_candidates` for this video, ordered by viral_score desc
    return {"candidates": []}


@router.post("")
async def create_clip(req: CreateClipRequest, user=Depends(get_current_user)):
    duration = req.end_seconds - req.start_seconds
    if not (15 <= duration <= 60):
        raise HTTPException(status_code=400, detail="Clip must be 15-60 seconds.")

    # TODO: insert `clips` row, status='queued'
    clip_id = "stub-clip-id"
    enqueue_job(
        job_type="render",
        payload={
            "clip_id": clip_id,
            "video_id": req.video_id,
            "start": req.start_seconds,
            "end": req.end_seconds,
            "aspect_ratio": req.aspect_ratio,
            "caption_style": req.caption_style,
            "remove_silence": req.remove_silence,
        },
    )
    return {"clip_id": clip_id, "status": "queued"}


@router.patch("/{clip_id}")
async def edit_clip(clip_id: str, req: TrimClipRequest, user=Depends(get_current_user)):
    """Re-trim or re-style an existing clip, triggers a re-render."""
    enqueue_job(
        job_type="render",
        payload={"clip_id": clip_id, "start": req.start_seconds, "end": req.end_seconds},
    )
    return {"clip_id": clip_id, "status": "queued"}


@router.get("")
async def list_clips(user=Depends(get_current_user)):
    """Clip library: all rendered clips across this user's videos."""
    # TODO: paginated query on `clips` joined with `videos`
    return {"clips": []}


@router.delete("/{clip_id}")
async def delete_clip(clip_id: str, user=Depends(get_current_user)):
    # TODO: delete row + purge storage object
    return {"deleted": clip_id}
