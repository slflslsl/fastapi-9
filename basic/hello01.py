# fastapi 서버 생성 실행

# 실행 (fastapi-9 폴더 경로기준 터미널에서 실행)
#1  uvicorn basic.hello01:app --reload
# basic 폴더 안에 hello01.py 파일 안에 있는 app을 실행
#  --reload: 코드를 저장하면 서버 자동으로 재시작 (개발시...)

# 또는 
#2 fastapi dev basic/hello01.py
# 둘중 편한 방법으로 쓰면 됨

# 브라우저에서 접속 경로
# http://127.0.0.1:8000
# http://127.0.0.1:8000/docs    =   Swagger UI(API 문서) : 자동생성된 API 문서 + 테스트
# http://127.0.0.1:8000/redoc    =  ReDoc : 읽기 좋은 API 문서
# http://127.0.0.1:8000/openapi.json    =     문서의 원본 데이터 (OpenAPI 규격)

# 종료하려면 실행중인 터미널 창에서 ctrl + c 눌러서 종료가 가능 리액트 서버 끌 때 마냥
from fastapi import FastAPI

# Scripts 폴더에 있는 python.exe 찾아서 마우스 우측클릭하고 copy path 누르고 Python:Select interpreter -> enter interpreter path.. 누르고 카피패스한 거 붙여넣기하면 경로 인식됨(끝)

# FastAPI 앱 객체 생성
# 서버 시작의 기본이 되는 객체
# 이 객체에 URL 경로(Route)를 등록함
app = FastAPI()


# -----------------------------------
# 1. 기본 경로 (GET)
# -----------------------------------

# GET 방식으로 "/" 경로에 요청이 들어오면
# 아래 welcome() 함수를 실행함
@app.get("/")
async def welcome() -> dict:
    # 딕셔너리(dict)를 반환
    # FastAPI가 자동으로 JSON 형식으로 변환해서 응답함
    return {"message": "Hello"}


# -----------------------------------
# 2. 비동기 함수 (async)
# -----------------------------------

# GET 방식으로 "/hello" 경로에 요청이 들어오면
# 아래 hello() 함수를 실행함
@app.get("/hello")
async def hello():
    # async 함수에서 await를 사용할 수 있음
    # 현재는 비동기 작업 없이 문자열만 반환하는 예제
    return {"message": "Hello Async"}


# -----------------------------------
# 3. 일반 함수 (동기 함수)
# -----------------------------------

# GET 방식으로 "/text" 경로에 요청이 들어오면
# 아래 text() 함수를 실행함
@app.get("/text")
def text():
    # 일반 문자열을 반환
    return "그냥 문자열"


# -----------------------------------
# 4. 리스트 반환
# -----------------------------------

# GET 방식으로 "/numbers" 경로에 요청이 들어오면
# 아래 numbers() 함수를 실행함
@app.get("/numbers")
def numbers():
    # 리스트(list)를 반환
    # FastAPI가 JSON 배열로 변환해서 응답함
    return [1, 2, 3, 4]

# async def
# def

# 서버 실행
# 1) uvicorn 8000번 포트로 서버 실행. 요청 대기.
# 2) 브라우저 GET / 요청 (request)
# 3) FastAPI 서버가 요청 인식 -> 경로+메서드가 맞는 함수를 찾아서 실행
# 4) 함수 내부 코드 실행 -> return 응답값 반환 처리 -> dict형태반환 -> json 포맷으로 변환되어 응답
# 응답 상태 코드 HTTP 200 OK = 정상(잘 도착)
# 5) 등록되지 않은 경로로 요청 -> {"detail": "Not Found"}   응답코드 404 Not Found

