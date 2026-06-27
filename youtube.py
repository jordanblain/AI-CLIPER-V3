"""
S3-compatible storage wrapper. Both Cloudflare R2 and Supabase Storage speak
the S3 API, so boto3 covers both -- only the endpoint/credentials differ.
"""
import boto3
from app.core.config import settings

_client = boto3.client(
    "s3",
    endpoint_url=settings.STORAGE_ENDPOINT,
    aws_access_key_id=settings.STORAGE_ACCESS_KEY,
    aws_secret_access_key=settings.STORAGE_SECRET_KEY,
)


def presign_put(key: str, content_type: str, expires_seconds: int = 3600) -> str:
    return _client.generate_presigned_url(
        "put_object",
        Params={"Bucket": settings.STORAGE_BUCKET, "Key": key, "ContentType": content_type},
        ExpiresIn=expires_seconds,
    )


def upload_file(local_path: str, key: str) -> str:
    _client.upload_file(local_path, settings.STORAGE_BUCKET, key)
    return key


def download_to_tmp(key: str) -> str:
    local_path = f"/tmp/{key.replace('/', '_')}"
    _client.download_file(settings.STORAGE_BUCKET, key, local_path)
    return local_path


def delete(key: str):
    _client.delete_object(Bucket=settings.STORAGE_BUCKET, Key=key)
