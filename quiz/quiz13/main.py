
# 간단한 todo api

# 실행 todos 폴더로 이동해서 서버 실행
# 해당 폴더 경로를 시작점 기준으로 다른 모듈을 import 수행
# cd todos
# uvicorn api:app --reload


from fastapi import FastAPI
from todo import todo_router #todos 폴더 기준으로 실행을 하면 동일 경로에 todo.py가 있음
from fastapi.staticfiles import StaticFiles  # 정적 파일 연결하기 위한 패키지
# api.py : FastAPi 앱 생성 + 경로별 라우터를 등록하는 시작파일
# todo.py : todo 관련 라우트 파일
# xxx.py
# zzz.py
# .......
#..........


app = FastAPI()

app.include_router(todo_router) # todo 라우터를 등록한다.

# app.include_router(todo_router, prefix="/api", tags=["todo"])
# # 127.0.0.1:8000/api/todo

# fastapi app에 static (정적)파일 연결 설정
# xxxxx:8000/static/파일경로
# view 템플릿 상에서 접근할 때는 url_for("static", path="파일명")
                                    # name 값
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def welcome() -> dict:
    return {"message": "todo app"}

