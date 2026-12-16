# todo 라우트 모음
# APIRouter = 경로를 기능별 파일로 구분을 해서 등록을 하기 위해서 사용함 (그러한 객체다)

from fastapi import APIRouter
from model import Todo

todo_router = APIRouter()

todo_list = [
    {"id": 1, "item": "환경구축"},
    {"id": 2, "item": "todos api 생성"},
]

@todo_router.get("/todo")
def retrieve_todos() -> dict:
    return {"todos": todo_list}

@todo_router.post("/todo")
# def add_todo(todo: dict) -> dict:
def add_todo(todo: Todo) -> dict: # Todo 객체 기준 검증 id(int) item(str)
    todo_list.append(todo)
    return {"message": "todo 저장 성공"}