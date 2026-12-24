
from pydantic import BaseModel


class Todo(BaseModel):
    id: int | None = None
    item: str
    done: bool = False

    model_config = {
        "json_schema_extra": {
            "example": [
                {"id": 3, "item": "BE테스트"}
            ]
        }
    }


# 수정 요청시 받을 데이터
class TodoItem(BaseModel):
    item: str

    model_config = {
        "json_schema_extra": {
            "example": [
                {"item": "요청이 item 이름 작성"}
            ]
        }
    }


class Item(BaseModel):
    item: str
    status: str


class TodoNested(BaseModel):
    id: int
    item: Item


# 전체 조회 응답 모델
class TodoItems(BaseModel):
    todos: list[TodoItem]

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "todos": [
                        {"item": "몰라몰라"},
                        {"item": "예시 할말"}
                    ]
                }
            ]
        }
    }


class TodoSingleItem(BaseModel):
    todo: Todo


class Message(BaseModel):
    message: str