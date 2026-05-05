import httpx
from fastapi import HTTPException

from app.config import REST_COUNTRIES_BASE_URL as _BASE


async def get_country(client: httpx.AsyncClient, name: str) -> dict:
    try:
        r = await client.get(f"{_BASE}/name/{name}")
        if r.status_code == 404:
            raise HTTPException(status_code=404, detail=f"País '{name}' no encontrado")
        r.raise_for_status()
        results = r.json()
        if not results:
            raise HTTPException(status_code=404, detail=f"País '{name}' no encontrado")
        data = results[0]
        return {
            "name": data["name"]["common"],
            "official_name": data["name"]["official"],
            "capital": next(iter(data.get("capital") or []), None),
            "region": data.get("region"),
            "subregion": data.get("subregion"),
            "population": data.get("population"),
            "flag": data.get("flag"),
            "languages": list(data.get("languages", {}).values()),
        }
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="REST Countries: timeout")
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=502, detail=f"REST Countries: HTTP {e.response.status_code}")
