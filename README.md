from fastapi import APIRouter, Depends, HTTPException

from app.api.auth import get_current_user

router = APIRouter()


def require_admin(user=Depends(get_current_user)):
    if not user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Admin access required.")
    return user


@router.get("/users")
async def list_users(admin=Depends(require_admin)):
    # TODO: paginated user list with plan, video/clip counts, storage used
    return {"users": []}


@router.get("/stats")
async def processing_stats(admin=Depends(require_admin)):
    # TODO: aggregate jobs by status/type, avg processing time, queue depth
    return {
        "jobs_by_status": {},
        "avg_render_seconds": None,
        "queue_depth": {"ingest": 0, "transcribe": 0, "analyze": 0, "render": 0, "publish": 0},
    }


@router.get("/storage")
async def storage_usage(admin=Depends(require_admin)):
    # TODO: sum storage_key sizes per user / total bucket usage
    return {"total_bytes": 0, "by_user": []}


@router.get("/errors")
async def error_logs(admin=Depends(require_admin), limit: int = 50):
    # TODO: query `error_logs` ordered by created_at desc
    return {"errors": []}
