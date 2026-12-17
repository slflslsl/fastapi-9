# [FastAPI 퀴즈4 - 경로/쿼리 매개변수]
from fastapi import FastAPI

app = FastAPI()
# 실행 : uvicorn quiz.quiz04:app --reload


# 아래 students 리스트를 사용합니다.

students = [
    {"id": 1, "name": "김민수", "grade": 1, "score": 88},
    {"id": 2, "name": "이영희", "grade": 2, "score": 95},
    {"id": 3, "name": "박철수", "grade": 2, "score": 72},
    {"id": 4, "name": "김민지", "grade": 3, "score": 91},
    {"id": 5, "name": "최지훈", "grade": 1, "score": 65},
]

# 문제1)
# GET /students  : 전체 학생 목록을 응답하세요.
# 쿼리 매개변수 grade(학년, 생략 가능)가 있으면 그 학년 학생만 응답하세요.
#   /students?grade=2

# 내팁 :  전체를 구하는 건 특정한걸 주소창에 입력하지 않은 상태 즉 None

@app.get("/students")
def get_students(grade: int | None = None):
    if grade is None:
        return {"전체학생목록": students}

    result = []

    for student in students:
        if student["grade"] == grade:
            result.append(student)

    return {"해당 학년의 학생 정보": result}


# 문제2)
# GET /students/{student_id}  : 번호가 같은 학생 한 명을 응답하세요.
# 없으면 {"message": "학생이 없습니다"} 를 응답하세요.
# student_id 는 1 이상만 허용하세요. (Path 검증)




# 문제3)
# GET /students/search/name  : 쿼리 매개변수 keyword(2글자 이상, 필수)가
# 이름에 들어있는 학생 목록을 응답하세요.
#   /students/search/name?keyword=김민



# 문제4)
# GET /students/top/{count}  : 점수가 높은 순서로 count 명을 응답하세요.
# 쿼리 매개변수 reverse=true 를 주면 점수가 낮은 순서로 응답하세요.
#   /students/top/3   /students/top/2?reverse=true
# 점수를 가져오는 함수
# 점수를 가져오는 함수





# 문제5)
# GET /calc/{op}  : op 는 add, sub, mul, div 중 하나(Enum)이고,
# 쿼리 매개변수 a, b(실수)를 계산한 결과를 응답하세요.
#   /calc/add?a=3&b=5  → {"op": "add", "a": 3.0, "b": 5.0, "result": 8.0}
# div 에서 b 가 0 이면 {"message": "0으로 나눌 수 없습니다"}
# '''

# from enum import Enum
# from typing import Annotated, Optional


# from fastapi import FastAPI, Path, Query


# app = FastAPI()


