from fastapi import FastAPI, APIRouter

# Todo 전용 라우터 만들기
todo_router = APIRouter()

# Todo 목록 조회
@todo_router.get("/todo")
def retrieve_todos():
    return {"message": "할 일 목록"}

