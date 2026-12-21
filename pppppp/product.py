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

class patch_model(BaseModel):
    name: str | None = None
    price: int | None = None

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

# 문제 2. 상품 목록 조회 (GET)
# - 경로: GET /products
# - 모든 상품을 조회한다.
# - 선택적 쿼리 매개변수 name을 받는다.
# - name이 전달되면 해당 이름과 일치하는 상품만 반환한다.
# - name이 없으면 전체 상품을 반환한다.

@products_router.get("/products")
def get_all_product(
    name: str | None = None
):
    if name is not None:
        result = []
        for gizon_name in products:
            if gizon_name["name"] == name:
                result.append(gizon_name)
        return {"검색결과: ": result}
    return {"전체결과: ": products}

    # if name is not None:
    #     result = [gizon_name for gizon_name in products if gizon_name["name"] == name]
    #     return {"검색결과: ": result}
    # return {"전체결과: ": products}

# 문제 3. 상품 단건 조회 (GET)
# - 경로: GET /products/{product_id}
# - 전달받은 product_id와 일치하는 상품 하나를 반환한다.
# - 해당 ID가 없으면 "상품을 찾을 수 없습니다."를 반환한다.

@products_router.get("/products/{product_id}")
def get_dangun(product_id: int):
    result = [gizon_product for gizon_product in products if gizon_product["id"] == product_id]
    if not result:
        return {"상품을 찾을 수 없습니다.."}
    return {"일치하는 상품: ": result}

# 문제 4. 상품 수정 (PUT)
# - 경로: PUT /products/{product_id}
# - 수정할 상품 정보를 전달받는다.
# - 해당 ID의 상품이 있으면 name, price를 수정한다.
# - 해당 ID의 상품이 없으면 "상품을 찾을 수 없습니다." 반환.
# 힌트:
# - 수정할 데이터는 Product_model로 전달받기
# - 기존 상품을 for문으로 찾기
# - 찾으면 기존 딕셔너리의 값을 변경하기

@products_router.put("/products/{product_id}")
def put_1(product_id: int, new_product: Product_model):
    for gizon_product in products:
        if gizon_product["id"] == product_id:
            gizon_product["name"] = new_product.name
            gizon_product["price"] = new_product.price
            return {"수정이 정상 완료되었습니다": products}
    return {"해당 상품을 찾을 수 없습니다."}

# 문제 5. 상품 삭제 (DELETE)
# - 경로: DELETE /products/{product_id}
# - 전달받은 product_id와 일치하는 상품을 삭제한다.
# - 해당 ID의 상품이 있으면 삭제 성공 메시지를 반환한다.
# - 해당 ID의 상품이 없으면 "상품을 찾을 수 없습니다."를 반환한다.
# 힌트

# 아까 도서 CRUD에서 사용했던 방식 기억나지?

@products_router.delete("/products/{product_id}")
def delete_p(product_id: int):
    for gizon_product in products:
        if gizon_product["id"] == product_id:
            products.remove(gizon_product)
            return {"삭제되었습니다": products}
    return {"상품을 찾을 수 없습니다."}

# 1. product_id로 수정할 상품을 찾는다.
# 2. 요청 본문에 전달된 항목만 수정한다. (name만 보내면 이름만, price만 보내면 가격만)
# 힌트: Pydantic 모델에서 수정할 필드들을 선택적으로 받을 수 있게 만들어야 해.

# 보통 상품 수정 API에서는 ID는 변경하지 않고 name, price만 수정하도록 만들어.

# 이유는 id가 상품을 식별하는 고유한 값이기 때문이야.

# 예를 들어:
# - PATCH /products/4 → ID가 4인 상품을 찾음.
# - 요청 본문에 {"price": 250000} → 가격만 변경.
# - ID 4는 그대로 유지.
# 이번 실습에서도 id는 수정 대상에서 제외하자.

# 그러면 PATCH용 Pydantic 모델에는 name, price만 넣으면 돼.

@products_router.patch("/products/{product_id}")
def patch_p(product_id: int, p_model: patch_model):
    for gizon_product in products:
        if gizon_product["id"] == product_id:
            final_data = p_model.model_dump(exclude_unset=True)
            gizon_product.update(final_data)
            return {"수정이 정상적으로 완료되었습니다: ": gizon_product}
    return {"해당 상품을 찾지 못했습니다."}