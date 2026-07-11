import base64
import json

from fastapi import Header, HTTPException


def get_auth(authorization: str = Header(...)) -> dict:
    """Extract the Supabase JWT and the user id from the Authorization header."""
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing bearer token")

    token = authorization.split(" ", 1)[1]
    try:
        payload = token.split(".")[1]
        payload += "=" * (-len(payload) % 4)
        user_id = json.loads(base64.urlsafe_b64decode(payload))["sub"]
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

    return {"token": token, "user_id": user_id}
