from contextlib import asynccontextmanager
from pathlib import Path

import httpx
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.config import APP_NAME, DEBUG
from app.routers import external

STATIC_DIR = Path(__file__).parent.parent / "static"


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.http_client = httpx.AsyncClient(timeout=10.0)
    yield
    await app.state.http_client.aclose()


app = FastAPI(title=APP_NAME, debug=DEBUG, lifespan=lifespan)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
app.include_router(external.router)


@app.get("/")
async def root():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/student")
async def student():
    return {"name": "Steff", "role": "Backend Developer", "task": "FastAPI VPS Lab"}


@app.get("/echo/{text}")
async def echo(text: str):
    return {"echo": text}


@app.get("/calculator/sum")
async def calculator_sum(a: float, b: float):
    return {"a": a, "b": b, "result": a + b}
