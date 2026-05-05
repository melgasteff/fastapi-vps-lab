import httpx
from fastapi import HTTPException

from app.config import OPEN_METEO_BASE_URL as _BASE
_LAT = -25.2867
_LON = -57.6477


async def get_weather_asuncion(client: httpx.AsyncClient) -> dict:
    try:
        r = await client.get(
            f"{_BASE}/forecast",
            params={"latitude": _LAT, "longitude": _LON, "current_weather": True},
        )
        r.raise_for_status()
        cw = r.json().get("current_weather")
        if cw is None:
            raise HTTPException(status_code=502, detail="Open-Meteo: respuesta inesperada")
        return {
            "city": "Asunción",
            "latitude": _LAT,
            "longitude": _LON,
            "temperature_c": cw["temperature"],
            "windspeed_kmh": cw["windspeed"],
            "weathercode": cw["weathercode"],
            "time": cw["time"],
        }
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="Open-Meteo: timeout")
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=502, detail=f"Open-Meteo: HTTP {e.response.status_code}")
