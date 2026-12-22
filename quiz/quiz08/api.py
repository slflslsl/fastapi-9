# app.py	FastAPI 객체 생성 및 라우터 등록

from fastapi import FastAPI
from .user import user_router

app = FastAPI()

app.include_router(user_router)