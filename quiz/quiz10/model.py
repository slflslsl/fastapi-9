from pydantic import BaseModel, Field


# 기본 도서 모델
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


# 도서 수정 요청 모델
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


# 도서 응답 모델 (stock 숨김)
class BookOut(BaseModel):
    id: int
    title: str
    author: str
    price: int = Field(ge=0)


# 도서 목록 응답 모델
class BookList(BaseModel):
    books: list[BookOut]


# 도서 통계 응답 모델
class BookStats(BaseModel):
    count: int
    total_stock: int
    avg_price: float