from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
from book import book_router, OutOfStockError

app = FastAPI()


# 라우터 등록
app.include_router(
    book_router,
    prefix="/api",
    tags=["도서"]
)


# 문제 3) 사용자 정의 예외 처리기
@app.exception_handler(OutOfStockError)
async def out_of_stock_handler(request, exc: OutOfStockError):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={
            "error": "OUT_OF_STOCK",
            "title": exc.title,
            "stock": exc.stock
        }
    )