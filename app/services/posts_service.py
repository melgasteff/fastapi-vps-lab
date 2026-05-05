import httpx
from fastapi import HTTPException

from app.config import JSONPLACEHOLDER_BASE_URL as _BASE


async def get_posts(client: httpx.AsyncClient) -> list:
    try:
        r = await client.get(f"{_BASE}/posts")
        r.raise_for_status()
        return r.json()
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="JSONPlaceholder: timeout")
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=502, detail=f"JSONPlaceholder: HTTP {e.response.status_code}")


async def get_todo(client: httpx.AsyncClient, todo_id: int) -> dict:
    try:
        r = await client.get(f"{_BASE}/todos/{todo_id}")
        if r.status_code == 404:
            raise HTTPException(status_code=404, detail=f"Todo {todo_id} no encontrado")
        r.raise_for_status()
        data = r.json()
        return {"id": data["id"], "title": data["title"], "completed": data["completed"]}
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="JSONPlaceholder: timeout")
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=502, detail=f"JSONPlaceholder: HTTP {e.response.status_code}")


async def get_post(client: httpx.AsyncClient, post_id: int) -> dict:
    try:
        r = await client.get(f"{_BASE}/posts/{post_id}")
        if r.status_code == 404:
            raise HTTPException(status_code=404, detail=f"Post {post_id} no encontrado")
        r.raise_for_status()
        return r.json()
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="JSONPlaceholder: timeout")
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=502, detail=f"JSONPlaceholder: HTTP {e.response.status_code}")
