from fastapi import APIRouter, Request
from app.services import posts_service, countries_service, weather_service

router = APIRouter(prefix="/external", tags=["external"])


@router.get("/todo/{todo_id}")
async def get_todo(todo_id: int, request: Request):
    return await posts_service.get_todo(request.app.state.http_client, todo_id)


@router.get("/posts")
async def list_posts(request: Request):
    return await posts_service.get_posts(request.app.state.http_client)


@router.get("/posts/{post_id}")
async def get_post(post_id: int, request: Request):
    return await posts_service.get_post(request.app.state.http_client, post_id)


@router.get("/country/{name}")
async def get_country(name: str, request: Request):
    return await countries_service.get_country(request.app.state.http_client, name)


@router.get("/weather/asuncion")
async def get_weather_asuncion(request: Request):
    return await weather_service.get_weather_asuncion(request.app.state.http_client)
