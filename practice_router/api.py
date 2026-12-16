from fastapi import FastAPI
from todo import todo_router

# FastAPI 앱 생성
app = FastAPI()
# Todo 라우터 등록
app.include_router(todo_router)
@app.get("/")
def welcome():
    return {"message": "메인 페이지"}

