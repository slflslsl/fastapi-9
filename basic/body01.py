# request body
# uvicorn basic.body01:app --reload

from typing import Annotated
from fastapi import FastAPI, Body
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name:str
    price:int

# 1. 바디(모델) + 경로 매개변수 + 쿼리 매개변수
# 이제 요청을 PUT으로 보낼 거임 GET 말고
#  PUT  /items/3?notify=true    body {"name": "펜", "price": 1000}

class User(BaseModel):
    username:str

@app.put("/items/{item_id}")
# def update_item(item_id: int, item: list[Item], notify: bool = False) -> dict:
def update_item(item_id: int, item:Item, notify: bool = False) -> dict:
    print(item_id)
    # print(body)
    print(item)
    print(notify)

    return {"message": "hi"}

#2. 요청 body에 모델이 두개면

@app.post("/orders")
def create_order(item:Item, user:User) -> dict:
    return {"item": item, "user": user}

# 3. 모델없이 바디값 그대로 받기
@app.post("/cart")
def add_cart(item: Item, quantity: Annotated[int, Body(ge=0)]) -> dict:
    return {"item": item, "quantity": quantity, "total": item.price * quantity} 

# 4. 모델 하나 body에 감싸서 요청 받기
    #{"item": {"name": "펜", "price":1000}}
@app.post("/wrap")
def wrap(item:Annotated[Item, Body(embed=True)]) -> dict:
    return {"item": item}

# 5. 바디 수신 데이터 사용
@app.post("/item")
def create_item(item:Item) -> dict:
    print(item) # class 타입 (모델)
    print(item.name)
    print(item.price)

    #class 모델 -> dict
    data = item.model_dump()

    data["price_with_tax"] = item.price * 1.1
    print(data)
    
    return data # data = 딕셔너리
    # return {"item": item}