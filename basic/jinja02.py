 #FastAPI
# 화면 view 구성용 템플릿 엔진 -> Jinja

# jinja2 패키지

# uvicorn basic.jinja02:app --reload

from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

from pathlib import Path
from datetime import datetime

app = FastAPI()

#templates 폴더 위치 : 현재 실행하는 이 파일(app)의 경로 아래 templates 폴더
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")

students = [
    {"name": "이름1", "score": 91},
    {"name": "이름2", "score": 80},
    {"name": "이름3", "score": 75},
    {"name": "이름4", "score": 50},
    {"name": "이름5", "score": 58},
    {"name": "이름6", "score": 60},
    {"name": "이름7", "score": 30},
]

@app.get("/")
def index(request: Request, login:bool = False):
    return templates.TemplateResponse(request, "jinja02.html", {
        "username": "사용자",
        "students": students,
        "empty_list": [],
        "scores": {"국어": 50, "영어": 60, "수학": 70},
        "login": login
        #"total": 총점
    }
)