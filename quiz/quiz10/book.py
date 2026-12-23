# uvicorn api:app --reload             // quiz10 폴더에서

from typing import Annotated
from fastapi import APIRouter, Query, HTTPException, status
from model import Book, BookUpdate, BookOut, BookList, BookStats

book_router = APIRouter()
book_list = []


# 문제 4) 책 찾기 함수
def find_book(book_id: int) -> Book:
    for book in book_list:
        if book.id == book_id:
            return book

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="해당 책이 없습니다."
    )


# 문제 1) 도서 추가
@book_router.post(
    "/books",
    status_code=status.HTTP_201_CREATED
)
def post_book(new_book: Book):
    for gizon_book in book_list:
        if gizon_book.id == new_book.id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="중복된 책입니다."
            )

    book_list.append(new_book)

    return {"message": "목록에 추가되었습니다."}


# 문제 2) 전체 도서 조회
@book_router.get("/books", response_model=BookList)
def get_all_book1(author: str | None = None):
    if author is not None:
        result = [
            book for book in book_list
            if book.author == author
        ]
        return {"books": result}

    return {"books": book_list}


# 도서 검색
@book_router.get("/books/search", response_model=BookList)
def search_books(keyword: Annotated[str, Query(min_length=1)]):
    result = [
        book for book in book_list
        if keyword in book.title
    ]

    return {"books": result}


# 도서 통계
@book_router.get("/books/stats", response_model=BookStats)
def books_stats():
    count = len(book_list)

    total_stock = sum(book.stock for book in book_list)

    if count == 0:
        avg_price = 0
    else:
        avg_price = sum(
            book.price for book in book_list
        ) / count

    return {
        "count": count,
        "total_stock": total_stock,
        "avg_price": avg_price
    }


# 문제 2) 특정 도서 조회
@book_router.get("/books/{book_id}", response_model=BookOut)
def get_one_book1(book_id: int):
    return find_book(book_id)


# 문제 1) 도서 수정
@book_router.put("/books/{book_id}")
def put_sujung1(book_id: int, sujung1: BookUpdate):
    gizon_book = find_book(book_id)

    gizon_book.title = sujung1.title
    gizon_book.author = sujung1.author
    gizon_book.price = sujung1.price
    gizon_book.stock = sujung1.stock

    return {"message": "수정되었습니다."}


# 문제 1) 도서 삭제
@book_router.delete(
    "/books/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_select_book(book_id: int):
    gizon_book = find_book(book_id)

    book_list.remove(gizon_book)

    return


# 문제 3) 재고 부족 사용자 정의 예외
class OutOfStockError(Exception):
    def __init__(self, title, stock):
        self.title = title
        self.stock = stock


# 문제 3) 도서 주문 및 재고 차감
@book_router.post("/books/{book_id}/order")
def order_book(book_id: int, quantity: int):
    gizon_book = find_book(book_id)

    if gizon_book.stock < quantity:
        raise OutOfStockError(
            gizon_book.title,
            gizon_book.stock
        )

    gizon_book.stock -= quantity

    return {
        "message": "주문 완료",
        "stock": gizon_book.stock
    }