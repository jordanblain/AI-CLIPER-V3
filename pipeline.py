"""
Publishes a rendered clip to YouTube as a Short using the YouTube Data API v3
resumable upload. Refresh tokens are stored encrypted in `youtube_connections`
and decrypted only in-process at publish time.
"""
from typing import List, Optional


def upload_short(
    clip_id: str,
    connection_id: str,
    title: str,
    description: str,
    tags: List[str],
    scheduled_at: Optional[str],
) -> dict:
    # TODO:
    # 1. Look up `youtube_connections` row for connection_id, decrypt refresh_token.
    # 2. Refresh access token via Google OAuth token endpoint.
    # 3. Download the clip's render from storage to a local temp file.
    # 4. Build googleapiclient `youtube.videos().insert()` resumable upload with
    #    snippet={title, description, tags}, status={privacyStatus, publishAt if scheduled}.
    # 5. Stream-upload via MediaFileUpload with chunking + retry on transient errors.
    # 6. Return {"video_id": <youtube_video_id>, "status": "published" | "scheduled"}.
    return {"video_id": "stub-youtube-video-id", "status": "scheduled" if scheduled_at else "published"}
