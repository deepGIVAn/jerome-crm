from fastapi import FastAPI
from src.base.controller import router as base_router

def register_routes(app: FastAPI):
    app.include_router(base_router)
