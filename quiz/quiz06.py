'''
[FastAPI 퀴즈6 - todo CRUD 확장]

실행 : uvicorn quiz.quiz06:app --reload
todos 폴더의 todo CRUD 를 참고해서 한 파일로 만드세요.
'''

from typing import Optional, Annotated
from fastapi import APIRouter, FastAPI
from pydantic import BaseModel


# Todo 모델
class Todo(BaseModel):
    id: int
    item: str
    done: bool = False

class No_id_Todo(BaseModel):
    item: str


todo_router = APIRouter()

todo_list: list[Todo] = []

app = FastAPI()
app.include_router(todo_router)


# 문제1)
# Todo 모델에 done(완료 여부, bool, 기본값 False) 필드를 추가하고
# POST /todo, GET /todo, GET /todo/{todo_id} 를 만드세요.


# POST = Create
# @todo_router.post("/todo")
# def create_todo(todo: Todo):
#     todo_list.append(todo)
#     return {"message": "Todo created", "todo": todo}


# GET = Read (전체 조회)
# @todo_router.get("/todo")
# def get_todo1():
#     return {"message": "Todo All read", "todo": todo_list}


# GET = Read (개별 조회)
@todo_router.get("/todo/{todo_id}")
def get_todo2(todo_id: int):
    for todo in todo_list:
        if todo_id == todo.id:
            return {"조회결과": todo}

    return {"message": "조회 실패하였습니다."}

# 문제2)
# POST /todo 에서 이미 같은 id 가 있으면 추가하지 말고
# {"message": "Todo with supplied ID already exists."} 를 응답하세요.
@todo_router.post("/todo")
def post_todo_munze2(new_todo: Todo):
    for gizon_todo in todo_list:
        if gizon_todo.id == new_todo.id:
            return {"message": "Todo with supplied ID already exists."}
    todo_list.append(new_todo)
    return {"message": "Todo created", "todo": new_todo}
    


# 문제3)
# GET /todo 에 쿼리 매개변수 done(생략 가능)을 추가해서
# /todo?done=true 이면 완료된 것만, false 면 완료 안 된 것만 응답하세요.
@todo_router.get("/todo")
def get_todo_monze3(done: bool | None = None):

    if done is None:
        return {"전체목록: ": todo_list}
    
    match_list = []

    for gizon_todo in todo_list:
        if gizon_todo.done == done:
            match_list.append(gizon_todo)

    if done == True:
        return {"완료된 할 일: ": match_list}
    if done == False:
        return {"미완료된 할 일: ": match_list}
        


# 문제4)
# PATCH /todo/{todo_id}/done 요청이 오면 그 todo 의 done 값을 반대로 바꾸세요. (True ↔ False)
# 응답 : {"message": "Todo status changed.", "todo": 바뀐 todo}
# @todo_router.patch("/todo/{todo_id}/done")
# def monze4(todo_id: int):
#     for gizon_todo in todo_list:
#         if gizon_todo.id == todo_id:
#             # 여기서 done 값을 반대로 바꾸기
#             gizon_todo.done = not gizon_todo.done
#             return {"message": "Todo status changed.", "todo": gizon_todo}

# 문제5)
# id 를 직접 입력하지 않아도 되는 POST /todo/auto 를 만드세요.
# 바디는 {"item": "..."} 만 받고, id 는 (현재 가장 큰 id + 1) 로 정해서 추가하세요. (목록이 비어있으면 1)
@todo_router.post("/todo/auto")
def munze5(new_todo: No_id_Todo):
    if len(todo_list) == 0:
        new_id = 1
    else:
        new_id = max(gizon_todo.id for gizon_todo in todo_list) + 1

    new_item = Todo (
        id = new_id,
        item = new_todo.item
    )

    todo_list.append(new_item)
    return {"message": "Todo created", "todo": new_item}
