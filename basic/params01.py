# 경로 매개변수

# URL에 포함된 값       /todo/1  /food/fd001  뭐 이런 식   (뒤에가 식별자. 매개변수)

#  경로에 {이름} 표시, 그리고 동일한 이름으로 매개변수 설정을 해주면 된다.
# 각 데이터는 변수의 타입힌트대로 자동 변환/검증

# uvicorn basic.params01:app --reload

from fastapi import FastAPI, Path# 가져오기
from typing import Annotated
from enum import Enum


app = FastAPI() # 연결, 객체 생성

todo_list = [
    {"id": 1, "item": "공부하기"},
    {"id": 2, "item": "밥먹기"},
]

# 1. 기본 경로 포함
#        /todo/1  /todo/123
@app.get("/todo/{todo_id}")   # 여기에 들어오는게 뒤에 들어가는 거 그거에 맞춰서 경로를 이동하는것
def get_single_todo(todo_id : int) -> dict:
    # 1 2
    for todo in todo_list:
        if todo["id"] == todo_id:
            return {"todo":todo}
    return {"message": "해당 id의 데이터가 없습니다."}
# 숫자인데 데이터로 안 만들어둔 경로로 들어가면 {"message": "해당 id의 데이터가 없습니다."} 
# 이게 출력 되고,
# /todo/vasdsaadsdsadsada 같은 숫자(int) 타입이 아닌 값을 전달시 422 응답 코드를 반환한다

# 2. 문자열 경로 매개변수, 여러개
@app.get("/users/{user_id}/posts/{post_id}") # /users/abc/posts/51 등등
def get_post(user_id:str, post_id:int) -> dict:
    return {"user_id" : user_id, "post_id": post_id}

# 3. 경로 등록시 순서 주의 ( 고정 경로 먼저 등록)
@app.get("/items/me")
def myy_item() -> dict:
    return {"item": "me아이템"}

@app.get("/items/{item_id}")
def get_item(item_id:int) -> dict:
    return {"item": item_id}

# 4. path 요청 경로의 검증, 문서 설명
@app.get("/products/{product_id}")
# def get_product(product_id: int) -> dict:
def get_product(product_id: Annotated[int, Path(title="상품번호", description="1 ~ 1000 범위 내", ge=1, le=1000)]) -> dict:
    return {"product_id": product_id}

# 5. 정해진 값들 중에서만 허용을 하는 Enum이라는 방식이 있다.
class Category(str, Enum):
    book = "book"
    food = 'food'
    toy = 'toy'

@app.get("/category/{category}")
def get_category(category: Category) -> dict:  # (검증하는 과정에서 book food toy만 가능한 상태가 된다)
    if category == Category.book:
        return {"category": category, "message": "도서코너"}
    # Category.food
    # Category.toy
    return {"category": category, "message": "그 외 코너"}

# 6. 파일 경로처럼 "/" 경로 표시 텍스트가 포함된 경우 {이름: path}
@app.get("/files/{file_path:path}")
def read_file(file_path: str) -> dict:
    return {"file_path": file_path}

