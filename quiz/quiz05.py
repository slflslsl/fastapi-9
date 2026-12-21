"""
경로 / 쿼리 매개변수 문제
범위 : 경로 매개변수 타입 변환, Path 검증, Enum, 쿼리 매개변수 기본값, Optional, Query 검증, list 쿼리, alias

실행 : uvicorn quiz.quiz05:app --reload (4-fastapi 폴더에서)
각 문제의 # TODO 부분을 채운 뒤 브라우저나 /docs 에서 요청해 보세요.
"""

from enum import Enum
from typing import Annotated

from fastapi import FastAPI, Path, Query

app = FastAPI()

# ------------------------------------------------------------
# 문제 1. 경로 매개변수 2개와 Enum
# ------------------------------------------------------------
# GET /students/{student_id}/scores/{subject}
# - student_id : 정수, 1 이상 100 이하 (Path 사용)
# - subject : kor, eng, math 중 하나만 허용 (Subject Enum 만들기)
# scores 에서 해당 학생의 과목 점수를 찾아 반환하세요.
# /students/1/scores/math → {"student_id": 1, "subject": "math", "score": 95}
# 학생이 없으면 → {"message": "학생이 없습니다"}
# /students/0/scores/math, /students/1/scores/art → 422 가 나오는지 확인



# http://127.0.0.1:8000/students/1/scores/math


scores = {
1: {"kor": 90, "eng": 85, "math": 95},
2: {"kor": 70, "eng": 100, "math": 80},
}

class Subject(str, Enum):
    kor = "kor"
    eng = "eng"
    math = "math"
    # subject : kor, eng, math 중 하나만 허용 (Subject Enum 만들기)

@app.get("/students/{student_id}/scores/{subject}/")
# student_id : 정수, 1 이상 100 이하 (Path 사용)
def get_student(student_id: Annotated[int, Path(ge=1, le=100)],
                subject: Subject
                ):

    if student_id not in scores:
        return {"message": "학생이 없습니다"}

    student_score = scores[student_id]

    # {"student_id": 1, "subject": "math", "score": 95}
    return {
        "student_id": student_id,
        "subject": subject.value,
        "score": student_score[subject.value]
    }

# ------------------------------------------------------------
# 문제 2. 페이지 나누기 (쿼리 매개변수 기본값과 검증)
# ------------------------------------------------------------
# GET /products?skip=0&limit=3
# - skip : 정수, 기본값 0, 0 이상
# - limit : 정수, 기본값 3, 1 이상 10 이하
# products 에서 skip 개를 건너뛰고 limit 개를 반환하세요. 전체 개수도 함께 반환합니다.
# /products → {"total": 7, "items": ["사과", "바나나", "포도"]}
# /products?skip=5&limit=3 → {"total": 7, "items": ["딸기", "수박"]}
# /products?limit=20 → 422

products = ["사과", "바나나", "포도", "귤", "배", "딸기", "수박"]

@app.get("/products")
def get_products(skip: Annotated[int, Query(ge=0)] = 0,
            limit: Annotated[int, Query(ge=1, le=10)] = 3  
            ):
    return {
        "total": len(products),
        "items": products[skip: skip + limit]
    }

# ------------------------------------------------------------
# 문제 3. 선택 쿼리 매개변수로 조건 검색
# ------------------------------------------------------------
# GET /books
# - keyword : 문자열 또는 None, 기본값 None (제목에 포함된 책)
# - min_price : 정수 또는 None, 기본값 None, 0 이상 (이 가격 이상)
# - max_price : 정수 또는 None, 기본값 None, 0 이상 (이 가격 이하)
# 값이 들어온 조건만 적용해서 걸러낸 책 목록과 개수를 반환하세요.
# min_price 가 max_price 보다 크면 {"message": "가격 범위가 잘못되었습니다"} 를 반환하세요.
# /books → 4권 전부
# /books?keyword=파이썬 → 2권
# /books?keyword=파이썬&max_price=30000 → 1권
# /books?min_price=30000&max_price=10000 → message

books = [
{"title": "파이썬 코딩 도장", "price": 32000},
{"title": "혼자 공부하는 파이썬", "price": 22000},
{"title": "FastAPI 웹 개발", "price": 30000},
{"title": "자바의 정석", "price": 36000},
]

