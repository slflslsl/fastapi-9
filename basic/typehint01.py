# 타입힌트

#FastAPI는 함수에 등록된 "타입 힌트"를 보고 
# 입력값 검사/변환을 수행하고,
# 문서에 반영이 된다.

print('typehint01.py') # 파이썬 코드 실행

# 1. 타입힌트 : 변수/매개변수/반환값(return) 자료형을 적어두기
#  파이썬 입장에서 보자면,
# 실행할 때 타입힌트를 검사하지 않는다

# fastAPI 입장 pydantic 입장에서 보자면, 
# 작성한 타입을 기반으로 검증을 수행한다.


name: str = '나이름'
age: int = 25
height: float = 175.6
is_student: bool = True # boolean

print(name, age, height, is_student)

age2: int = '스물일곱살' # 오류가 발생하지 않고, 실행됨
print(age2)

#----------------------------------------------1216




def average(nums: list[float]) -> float:
    return sum(nums) / len(nums)

print(average([50, 66.5, 70]))

def find_user(user_id: int) -> Optional[str]:
    user = {1: '나이름', 2: '다이름'}
    return user.get(user_id) # dict에서 key값으로 찾기  .get   -> 없으면 None

print(find_user(1))
print(find_user(2))
print(find_user(3))

nickname: str | None = None

def greet2(name:str, nickname:str | None = None):
    if nickname is None:
        print(name, ' 안녕하세요')
    else:
        print(name, ' 안녕하세요 ', nickname)

print(greet2('abc'))
print(greet2('abc', 'nick'))

# Union 여러 타입 중에 하나가 들어올 수도 있다는 뜻
from typing import Union
def to_text(value: Union[int, float, str]) -> str:
    return str(value)

print(to_text(123), to_text(12.456),  to_text("aaadf"),  to_text(True))

# 타입힌트의 타입으로 클래스도 사용 가능
class Todo: # 이 클래스를 아래 show함수의 매개변수로 넣음
    def __init__(self, id, item):
        self.id = id
        self.item = item

# ---------------
# 매개변수로 클래스인(클래스타입인) Todo를 받겠다
def show(todo: Todo) -> None :
    print(todo.id, todo.item)

td1 = Todo(1, '커피')

show(td1)

show(Todo(2, '콜라'))

# 데코레이터
# 함수를 받아서 기능을 붙이거나, 어딘가에 등록하는 함수 @이름 형식으로 사용

def log(func):

    def wrapper(*args, **kwargs):
        print('[시작]')
        result = func(*args, **kwargs)
        print('[끝]')
        return result
    return wrapper

@log          # log(say_hello) 로그라는 함수에 say_hello함수를 넣어주겠다
def say_hello(name: str):
    print("hello~", name)

say_hello('나나')

@log
def say_bye(name: str):
    print("bye~", name)

say_bye('다다')

# 이런식으로 어느줄에 뭘 넣겠다 (뭘 실행하겠다)라는 구조화가 가능함

# 8. fastapi에서 @app.get("/") 경로에 함수를 등록하는 데코레이터
#    작동을 흉내낸 예시

class MiniApp:
    def __init__(self):
        self.routes = {}    # 경로         # {"/hello", hello함수}

    def get(self, path: str): # 데코레이터 생성 함수
        def decorator(func): 
            self.routes[path] = func #path(경로)에 함수를 등록
            return func
        return decorator

    def request(self, path:str): # 해당 경로로 요청이 들어왔을 때 실행할 함수
        if path in self.routes:
            return self.routes[path]()

        return {'detail' : 'Not Found'}


app = MiniApp()

@app.get("/")
def index():
    return {'message', 'hello index'}

@app.get("/about")
def about():
    return {'message': 'about page', 'path': 'about'}

print(app.routes)
print(app.request('/'))
print(app.request('/about'))
print(app.request('/none'))

# 브라우저가 어떤 특정 주소로 접속하면 
# uvicorn이라는 서버가 요청을 수령을 해서 
# fastapi app으로 전달해주고 
# 내부적으로 요청 경로별 실행할 함수를 호출한다.
# (등록된 경로 + 등록된 함수 찾기) -> 매개변수 준비(정리) -> 함수 호출 -> 결과값 반환 
