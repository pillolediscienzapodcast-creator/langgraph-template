import json
import urllib.request

from app.core.config import SUPABASE_ANON_KEY, SUPABASE_URL

TABLE_URL = f"{SUPABASE_URL}/rest/v1/conversations"


def _request(method: str, url: str, token: str, body: dict | None = None,
             prefer: str | None = None):
    headers = {
        "apikey": SUPABASE_ANON_KEY,
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    if prefer:
        headers["Prefer"] = prefer

    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(request) as response:
        raw = response.read()
    return json.loads(raw) if raw else None


def save_conversation(token: str, user_id: str, row: dict) -> None:
    _request("POST", TABLE_URL, token, body={"user_id": user_id, **row},
             prefer="return=minimal")


def list_conversations(token: str, user_id: str) -> list:
    url = f"{TABLE_URL}?user_id=eq.{user_id}&order=created_at.desc"
    return _request("GET", url, token) or []


def delete_conversations(token: str, user_id: str) -> None:
    _request("DELETE", f"{TABLE_URL}?user_id=eq.{user_id}", token)
