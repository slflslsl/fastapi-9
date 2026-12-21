from pydantic import BaseModel, Field

class Book(BaseModel):
    id: int
    title: str
    author: str
    price: int = Field(ge=0)
    stock: int = 0

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 1,
                    "title": "혼자 공부하는 파이썬",
                    "author": "윤인성",
                    "price": 22000,
                    "stock": 10
                }
            ]
        }
    }

class BookUpdate(BaseModel):
    title: str
    author: str
    price: int
    stock: int

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "title": "파이썬 웹 개발",
                    "author": "홍길동",
                    "price": 30000,
                    "stock": 5
                }
            ]
        }
    }