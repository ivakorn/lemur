from dishka import make_async_container
from dishka.integrations.fastapi import setup_dishka
from fastapi import FastAPI
from app.config import Config
from app.controllers.http import url_router
from app.ioc import AppProvider
from fastapi.middleware.cors import CORSMiddleware


config = Config()
container = make_async_container(AppProvider(), context={Config: config})

def get_app() -> FastAPI:
    fastapi_app = FastAPI(title="lemur")
    fastapi_app.include_router(url_router)
    fastapi_app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
    )
    setup_dishka(container, fastapi_app)
    return fastapi_app

