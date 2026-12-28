from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import HttpConfig

def setup_cors(app: FastAPI, config: HttpConfig) -> None:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=config.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
