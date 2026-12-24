# cd quiz/quiz13
# uvicorn main:app --reload


from pathlib import Path as FilePath

from fastapi import (
    APIRouter,
    Path,
    status,
    HTTPException,
    Request,
    Form
)

from fastapi.templating import Jinja2Templates
from typing import Annotated
from fastapi.responses import RedirectResponse
from model import Todo, TodoItem, TodoItems


todo_router = APIRouter()

templates = Jinja2Templates(
    directory=FilePath(__file__).parent / "templates"
)


# DB 대신 사용할 Todo 목록
todo_list = [
    Todo(id=1, item="item1"),
    Todo(id=2, item="item2")
]


# 전체 조회 : GET /todo
@todo_router.get("/todo")
def retrieve_todos(
    request: Request,
    filter: str | None = None
):
    # 문제5 : 완료 / 미완료 필터링
    if filter == "done":
        filtered_todos = [
            todo for todo in todo_list
            if todo.done
        ]

    elif filter == "todo":
        filtered_todos = [
            todo for todo in todo_list
            if not todo.done
        ]

    else:
        filtered_todos = todo_list

    return templates.TemplateResponse(
        request,
        "todo.html",
        {
            "todos": filtered_todos,
            "all_todos": todo_list,
            "filter": filter
        }
    )


# 모델 형태로 전체 조회 : GET /todo/model
@todo_router.get("/todo/model")
def retrieve_todos_model() -> TodoItems:

    items = [
        TodoItem(item=todo.item)
        for todo in todo_list
    ]

    return TodoItems(todos=items)


# 단건 조회 : GET /todo/{todo_id}
@todo_router.get("/todo/{todo_id}")
def get_todo(
    request: Request,
    todo_id: Annotated[int, Path(title="todo 조회시 식별자 id")]
):

    for todo in todo_list:
        if todo.id == todo_id:

            return templates.TemplateResponse(
                request,
                "todo.html",
                {"todo": todo}
            )

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="해당 ID 없습니다"
    )


# 생성 : POST /todo
@todo_router.post("/todo")
def add_todo(
    todo: Annotated[Todo, Form()]
):

    # 새로운 ID 부여
    todo.id = max((t.id for t in todo_list), default=0) + 1

    # 목록에 추가
    todo_list.append(todo)

    # PRG 패턴 : POST → Redirect → GET
    return RedirectResponse(
        "/todo",
        status_code=status.HTTP_303_SEE_OTHER
    )


# 문제3 : 완료 상태 변경
# POST /todo/{todo_id}/done
@todo_router.post("/todo/{todo_id}/done")
def complete_todo(todo_id: int):

    for gizon_todo in todo_list:
        if gizon_todo.id == todo_id:

            gizon_todo.done = not gizon_todo.done

            return RedirectResponse(
                "/todo",
                status_code=status.HTTP_303_SEE_OTHER
            )

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="해당 ID 없습니다"
    )


# 문제4 : 화면에서 삭제
# POST /todo/{todo_id}/delete
@todo_router.post("/todo/{todo_id}/delete")
def delete_todo_from_screen(todo_id: int):

    for gizon_todo in todo_list:
        if gizon_todo.id == todo_id:

            todo_list.remove(gizon_todo)

            return RedirectResponse(
                "/todo",
                status_code=status.HTTP_303_SEE_OTHER
            )

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="해당 ID 없습니다"
    )


# 수정 : PUT /todo/{todo_id}
@todo_router.put("/todo/{todo_id}")
def update_todo(
    todo_data: TodoItem,
    todo_id: int
):

    for todo in todo_list:
        if todo.id == todo_id:

            todo.item = todo_data.item

            return {"message": "todo update 성공"}

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="해당 ID 없습니다"
    )


# 삭제 : DELETE /todo/{todo_id}
@todo_router.delete("/todo/{todo_id}")
def delete_todo(todo_id: int):

    for todo in todo_list:
        if todo.id == todo_id:

            todo_list.remove(todo)

            return {"message": "삭제되었습니다."}

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="해당 ID 없습니다"
    )


# 전체 삭제 : DELETE /todo
@todo_router.delete("/todo")
def delete_all():

    todo_list.clear()

    return {"message": "전체 삭제되었습니다."}