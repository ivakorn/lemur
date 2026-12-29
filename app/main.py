from dishka import make_async_container
from dishka.integrations.fastapi import setup_dishka
from fastapi import FastAPI
from app.config import Config
from app.controllers.http import url_router
from app.ioc import AppProvider
from fastapi.middleware.cors import CORSMiddleware
from app import middlewares

config = Config()
container = make_async_container(AppProvider(), context={Config: config})

def get_fastapi_app(config: Config) -> FastAPI:
    fastapi_app = FastAPI(title="lemur")
    fastapi_app.include_router(url_router) 
    setup_dishka(container, fastapi_app)
    middlewares.setup_cors(fastapi_app, config.http)
    return fastapi_app

def get_app() -> FastAPI:
    fastapi_app = get_fastapi_app(config)
    return fastapi_app