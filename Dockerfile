"""
Auth is handled primarily by Clerk/Auth.js on the frontend. This router only
verifies the incoming session token on protected backend routes and
upserts a local `users` row mirroring the auth provider's user.
"""
from fastapi import APIRouter, Depends, HTTPException, Header

router = APIRouter()


async def get_current_user(authorization: str = Header(default="")):
    """
    Verifies a Clerk/Auth.js session JWT passed in the Authorization header
    and returns (or creates) the matching local user row.
    Replace the stub check below with real JWT verification
    (Clerk: `clerk_backend_api`, Auth.js: verify the JWT with your secret).
    """
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing bearer token")

    token = authorization.removeprefix("Bearer ").strip()
    if not token:
        raise HTTPException(status_code=401, detail="Invalid token")

    # TODO: verify token against Clerk/Auth.js, fetch claims, upsert user row.
    return {"id": "stub-user-id", "email": "user@example.com", "is_admin": False}


@router.get("/me")
async def me(user=Depends(get_current_user)):
    return user
