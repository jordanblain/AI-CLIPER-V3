import uuid
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.api.auth import get_current_user
from app.workers.queue import enqueue_job

router = APIRouter()


class YouTubeIngestRequest(BaseModel):
    url: str
    ownership_attested: bool = Field(..., description="User confirms rights to this video")
    clip_length_min: int = 15
    clip_length_max: int = 60


class PresignUploadRequest(BaseModel):
    filename: str
    content_type: str
    ownership_attested: bool


@router.post("/youtube")
async def ingest_youtube_url(req: YouTubeIngestRequest, user=Depends(get_current_user)):
    if not req.ownership_attested:
        raise HTTPException(
            status_code=400,
            detail="You must confirm you own or have rights to this video.",
        )
    if not (15 <= req.clip_length_min <= req.clip_length_max <= 60):
        raise HTTPException(status_code=400, detail="Invalid clip length range (15-60s).")

    video_id = str(uuid.uuid4())
    # 1. Insert `videos` row (source_type='youtube', status='queued', ownership_method='user_attestation')
    # 2. Enqueue ingest job -> worker runs yt-dlp, uploads master to R2, updates video.storage_key
    enqueue_job(
        job_type="ingest",
        payload={
            "video_id": video_id,
            "source": "youtube",
            "url": req.url,
            "clip_length_min": req.clip_length_min,
            "clip_length_max": req.clip_length_max,
        },
    )
    return {"video_id": video_id, "status": "queued"}


@router.post("/presign-upload")
async def presign_upload(req: PresignUploadRequest, user=Depends(get_current_user)):
    """
    Returns a presigned PUT URL for direct browser -> R2/Supabase upload.
    The API never proxies raw video bytes -- this keeps large-file uploads
    off the request/response cycle entirely (supports multi-GB / 1h+ videos).
    """
    if not req.ownership_attested:
        raise HTTPException(status_code=400, detail="Ownership attestation required.")

    video_id = str(uuid.uuid4())
    storage_key = f"masters/{video_id}/{req.filename}"

    # TODO: call storage SDK (boto3 for R2, supabase-py for Supabase) to generate
    # a presigned PUT URL valid for e.g. 1 hour, scoped to storage_key.
    presigned_url = f"https://example-storage.local/{storage_key}?signature=stub"

    return {
        "video_id": video_id,
        "storage_key": storage_key,
        "upload_url": presigned_url,
        "method": "PUT",
    }


@router.post("/{video_id}/confirm-upload")
async def confirm_upload(video_id: str, user=Depends(get_current_user)):
    """Frontend calls this once the direct-to-storage upload completes."""
    enqueue_job(job_type="ingest", payload={"video_id": video_id, "source": "upload"})
    return {"video_id": video_id, "status": "queued"}


@router.get("/{video_id}")
async def get_video(video_id: str, user=Depends(get_current_user)):
    # TODO: fetch from DB, include status, transcript availability, candidate count
    return {"video_id": video_id, "status": "transcribing"}


@router.get("")
async def list_videos(user=Depends(get_current_user)):
    # TODO: paginated list of this user's videos with status
    return {"videos": []}
