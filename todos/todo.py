# todo 라우트 모음
# APIRouter = 경로를 기능별 파일로 구분을 해서 등록을 하기 위해서 사용함 (그러한 객체다)

from typing import Annotated

from fastapi import APIRouter, Path
from model import Todo, TodoItem

todo_router = APIRouter()

todo_list = [
    # {"id": 1, "item": "환경구축"},
    # {"id": 2, "item": "todos api 생성"},
    Todo(id=1, item="item1"),
    Todo(id=2, item="item2"),
]


# 전체 조회 : get /todo
# return : todos 전체목록
@todo_router.get("/todo")
def retrieve_todos() -> dict:
    return {"todos": todo_list}


# 단건조회 : get /todo/1
# 식별자 기준으로 조회
@todo_router.get("/todo/{todo_id}")
def get_todo(todo_id: Annotated[int, Path(title="todo 조회시 식별자 id")]) -> dict:
    # todo_id와 같은 id를 가진 todo return
    for todo in todo_list:
        if todo.id == todo_id:  # model 객체 타입인 경우
            return {"todo": todo}

    return {"message": "일치하는 todo가 없습니다"}


@todo_router.post("/todo")
def add_todo(todo: Todo) -> dict:  # Todo 객체 기준 검증 id(int) item(str)
    todo_list.append(todo)
    return {"message": "todo 저장 성공"}


# 요청 바디 (HTTP 요청 request header/body)
# 매개변수 선언 pydantic 모델 타입(BaseModel) -> 요청 바디(JSON) 텍스트를 읽어서 자동 변환
# 기본 타입(int, str) -> 경로변수 {이름}    만약 경로에 없으면 -> 쿼리 매개변수 ?키=값
# 기본타입 str -> request body 받는 경우 Annotated[str, Body()]

# crud
# c reate
# r ead
# u pdate
# d elete


#  수정 (update)
@todo_router.put("/todo/{todo_id}")
def update_todo(todo_data: TodoItem, todo_id: int) -> dict:
    for todo in todo_list:
        if todo.id == todo_id:
            todo.item = todo_data.item
            return {"message": "todo update 성공"}
    return {"message": "업데이트 실패. 존재하지 않는 ID입니다."}

# 삭제 (delete)
# DELETE   /todo/1      id 1번을 찾아서 삭제     body 없음
@todo_router.delete("/todo/{todo_id}")
def delete_todo(todo_id: int) -> dict:
    # for index in range(len(todo_list)): # 3개 있다면 0 1 2 이런식으로 돌아
    #     if todo_list[index].id == todo_id:         # 내가 지금 찾으려는 대상이 뭔지 
    #         todo_list.pop(index) # 해당 index 위치의 값을 삭제
    #         return {"message": "삭제되었습니다."}

    for todo in todo_list:
        if todo.id == todo_id:
            todo_list.remove(todo)
            return {"message": "삭제되었습니다."}
    return {"message": "삭제 실패. 존재하지 않는 ID입니다."}

# 전체삭제
# delete  /todo
@todo_router.delete("/todo")
def delete_all() -> dict:
    todo_list.clear()
    return {"message": "전체삭제가 되었습니다."}

'''
todo CRUD

POST    /todo         생성(create) 바디 Todo 모델객체
GET     /todo         전체조회(read)
GET     /todo/{todo_id} 단건조회(read)  (id에 일치하는 todo)
PUT    /todo/{todo_id} 수정(update) 바디 TodoItem (변경할 item 값)
DELETE /todo/{todo_id} 삭제(delete)  (id에 일치하는 todo)
DELETE /todo           전체삭제(delete)
'''
