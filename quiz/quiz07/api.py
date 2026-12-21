from fastapi import FastAPI
from book import book_router

app = FastAPI()

# book_router 등록
app.include_router(book_router, prefix="/api", tags=["도서"])