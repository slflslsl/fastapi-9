# ## 문제2) book.py - APIRouter (book_router)

# | 메서드 | 경로 | 기능 |

# |---|---|---|

# | POST | /books | 도서 추가 (같은 id 가 있으면 추가하지 않고 메시지) |

# | GET | /books | 전체 조회. 쿼리 매개변수 author(생략 가능)가 있으면 저자가 같은 책만 |

# | GET | /books/{book_id} | 단건 조회 |

# | PUT | /books/{book_id} | 수정 |

# | DELETE | /books/{book_id} | 삭제 |
from typing import Annotated
from fastapi import APIRouter, Query
from model import Book, BookUpdate

book_router = APIRouter()

book_list = []

@book_router.post("/books")
def post_book(new_book: Book):
    for gizon_book in book_list:
        if gizon_book.id == new_book.id:
            return {"message: 중복된 책입니다.": book_list}
    book_list.append(new_book)
    return {"message: 목록에 추가 되었습니다.": book_list}

@book_router.get("/books")
def get_all_book1(author: str | None = None):
    if author is not None:
        return {"books": [book for book in book_list if book.author == author]}
    
    return {"books": book_list}


# | PUT | /books/{book_id} | 수정 |
@book_router.put("/books/{book_id}")
def put_sujung1(book_id: int, sujung1: BookUpdate):
    for gizon_book in book_list:
        if gizon_book.id == book_id:
            gizon_book.title = sujung1.title
            gizon_book.author = sujung1.author
            gizon_book.price = sujung1.price
            gizon_book.stock = sujung1.stock
            return {"message: ": book_list}
    return {"message: ": "수정을 실패했습니다."}

@book_router.delete("/books/{book_id}")
def delete_select_book(book_id: int):
    for gizon_book in book_list:
        if gizon_book.id == book_id:
            book_list.remove(gizon_book)
            return {"message: ": "삭제에 성공하였습니다."}

    return {"message: ": "삭제에 실패하였습니다."}

# 문제 3 

@book_router.get("/books/search")
def search_books(keyword: Annotated[str, Query(min_length=1)]) -> dict:
    result = [book for book in book_list if keyword in book.title]
    return {"books": result, "keyword": keyword}

## 문제4)
# GET /books/stats : 전체 책 권수, 재고 합계, 평균 가격을 응답하세요.
# `{"count": 3, "total_stock": 12, "avg_price": 27000.0}`  
# (책이 없으면 avg_price 는 0)

@book_router.get("/books/stats")
def books_stats() -> dict:
    count = len(book_list) # 전체 책 권수
    if book_list:  # 재고 합계
        total_stock = sum(book.stock for book in book_list) 
    else:
        total_stock = 0
        
# 전체 책 가격 / 책의 권수
    if count == 0:
        avg_price = 0
    else:
        avg_price = sum(book.price for book in book_list) / count # 전체가격 / count

    return {"count": count, "total_stock": total_stock}


@book_router.get("/books/{book_id}")
def get_one_book1(book_id: int):
    for gizon_book in book_list:
        if gizon_book.id == book_id:
            return {"message: ": gizon_book}
    return {"message: ": "없어요"}
