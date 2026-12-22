from fastapi import FastAPI, HTTPException, status, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel

# uvicorn basic.error01:app --reload

app = FastAPI()

stock = {"apple": 3, "banana": 0}

# 1. HTTPException 세팅         + 헤더 세팅 가능
@app.get("/fruits/{name}")
def get_fruit(name: str) -> dict:
    if name not in stock:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="없는 상품입니다.",
                            headers={"X-Error": "fruit not found"})

    return {"name": name, "stock": stock[name]}

# 2. 사용자 정의 예외 클래스
class OutOfStockError(Exception): # 기존 Exception을 상속 받아서 그대로 사용가능
    def __init__(self, name: str):
        self.name = name

# 3. 예외 처리기 등록: 특정 Error(Exception)이 발생하면 예외 처리를 담당해라라고 등록을 하는 것.
@app.exception_handler(OutOfStockError) # OutOfStockError 발생하면 이 함수를 
def out_of_stock_handler(request: Request, ex: OutOfStockError):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"error ": "OUT_OF_STOCK", 
                 "message: ": ex.name + "재고가 없음", "path": request.url.path}
    )

@app. get("/bugtest")
def bugtest(name: str) -> int:
    if stock.get(name, 0) <= 0:
        raise OutOfStockError(name)
    return stock[name]

@app.post("/fruits/{name}/buy")
def buy_fruit(name: str) -> dict:
    # 과일 구매
    # 구매 후 남은 잔여 재고 응답을 할거임
    left = buy(name)
    # if left == -99:
    #   return ["message": "재고가 없네요"]

    # try:
    #     left = buy(name)
    # except:

    return {"message : ": name + "구매완료","left": left}

def buy(name: str) -> int:
    if stock.get(name, 0) <= 0:
        raise OutOfStockError(name) # 못찾으면 or 재고가 없으면 raise
        # return -99

    stock[name] = stock[name] - 1 # 구매했다는 가정에 재고를 -1을 한다
    return stock[name] # 남은 재고 return

# 4. 요청 -> model 제약 -> 검증
# 422(검증오류) RequestValidationError 

class Order(BaseModel):
    name:str
    quantity: int

@app.post("/orders")
def create_order(order:Order):
    return {"order": order}

@app.exception_handler(RequestValidationError)
def request_validation_handler(request:Request, ex: RequestValidationError):
    errors= []
    for err in ex.errors():
        errors.append({"field": ".".join(str(x) for x in err["loc"]), "message": err["msg"]})
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content={"message": "잘못된 요청입니다. 요청 값을 확인하세요", "errors": errors}
    )

# 5. 500 Internal Server Error
@app.get("/bug")
def bug():
    return 1 / 0 # ZeroDivisionError


# @app.exception_handler(Exception) # 거의 대부분 에러 다 잡는 용도
# @app.exception_handler(ZeroDivisionError) # 딱 지정한 거 하나 잡아도 됨 지정해서
