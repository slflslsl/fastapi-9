from fastapi import FastAPI
from datetime import date

app = FastAPI()

@app.get("/")
def quiz_1():
    return {"message": "퀴즈1 API 입니다"}

@app.get("/me")
def quiz_2(): 
    return {"name": "홍길동", "age": 25, "hobby": ["축구", "게임"]}

menu_list = [{"name": "아메리카노", "price": 4500}, {"name": "라떼", "price": 5000}, {"name": "녹차", "price": 4800}]

@app.get("/menu")
def quiz_3(): 
    return menu_list

@app.get("/menu/cheap")
def quiz_4(): 
    iha_5000 = []

    for iha_menu in menu_list:
         if iha_menu["price"] < 5000:
             iha_5000.append(iha_menu["name"])

    return iha_5000
# 문제5)
# GET /today  요청에 오늘 날짜와 요일을 응답하세요. (datetime 모듈 사용)
# {"date": "2026-11-16", "weekday": "월"}

@app.get("/today")
def today():
    weekdays = ["월", "화", "수", "목", "금", "토", "일"]
    d = date.today()

    result = {
        "date": str(d),
        "weekday": weekdays[d.weekday()]
    }

    return result


# 문제6)
# /docs 에 들어가서 위 API 들을 Try it out → Execute 로 실행해 보고,
# 없는 경로(/abc) 로 요청하면 어떤 응답과 상태 코드가 오는지 확인하세요.
# '''

# {"detail":"Not Found"}