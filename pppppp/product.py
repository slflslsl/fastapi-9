# 상품 관리 API

from fastapi import FastAPI, APIRouter
from pydantic import BaseModel
from typing import Annotated

products_router = APIRouter()
app = FastAPI()
app.include_router(products_router)

products = [
    {"id": 1, "name": "키보드", "price": 30000},
    {"id": 2, "name": "마우스", "price": 15000}
]

class Product_model(BaseModel):
    id: int
    name: str
    price: int

# 문제 1. 상품 추가 (POST)
# - 경로: /products
# - 새로운 상품을 전달받는다.
# - 같은 ID가 이미 있으면 추가하지 않는다.
# - 중복이 아니면 리스트에 추가한다.

@products_router.post("/products")
def post_product(new_product: Product_model):
    for gizon_product in products:
        if gizon_product["id"] == new_product.id:
            return {"message": "중복된 ID입니다."}

    products.append(new_product.model_dump())
    return {"message": "추가되었습니다.", "products": products}