# pydantic 모델

# pydantic : 타입 힌트로 데이터 모양을 정의. -> 자동으로 검사 및 변환하는 라이브러리
#           fastapi 요청 바디 검증과 응답에 pydantic 모델을 활용

# fastapi-9 경로 python basic/pydantic01.py
from pydantic import BaseModel
# 1. 모델 정의 : BaseModel 상속하고 클래스 속성에 타입힌트를 작성한다.
class Todo(BaseModel): # 매개변수로 BaseModel을 넣으면 알아서 자동으로 검사 및 변환할게!
    id: int
    item: str 

# 2. 객체 만들기
todo1 = Todo(id=1, item='공부')
print(todo1)
print(todo1.id, todo1.item)

# 3. 딕셔너리로 선언해서 만들기
data2 = {'id':2, 'item':'낮잠'}
todo2 = Todo(**data2) # **언패킹 
print(todo2)

print()
# 4. 자동 형변환 : 바꿀 수 있으면 타입에 맞게 변형을 해준다.
todo3 = Todo(id="3", item="밥먹기") # int 타입 위치에 문자열 "3" 을넣었음
print(todo3)
print(todo3.id)
print(type(todo3.id))

# 5. 검증 실패 : 필수 매개변수가 없거나, 값(타입)이 잘못되거나 등 요청이 잘못된 케이스
# FastAPI 요청에서 검증 실패하면 422 응답코드로 응답을 진행함
# todo4 == Todo(id="abc", item="휴식")     # "123"은 숫자로 바꿀 수 있지만 "abc"는 숫자로 바꿀 방법이 없어서 에러남
# 검증실패 -> ValidationError 발생 (검증 실패)
from pydantic import ValidationError
try:
    todo4 = Todo(id="abc", item="휴식")
except ValidationError as e:
    print("검증실패: ", e.error_count(), '개')
    for err in e.errors():
        print(' ', err['loc'], err['type'], err['msg'])

print()
print()
print()

try:
    todo4 = Todo(id=4) # item 매개변수 누락시
except ValidationError as e:
    print("검증실패: ", e.error_count(), '개')
    for err in e.errors():
        print(' ', err['loc'], err['type'], err['msg'])

# 6. 기본값, 선택값(옵션)
from typing import Optional

class User(BaseModel):
    name: str
    age: int = 0  #기본값이 설정돼있는 거임. 그렇다는 건 생략이 가능하다는 것
    email: Optional[str] = None  # 없으면 기본값이 None인 것
    hobbies: list[str] = [] # 없으면 빈 리스트로 처리할 거임 리스트로 처리할 거긴 한데


#pydantic에서 Optional 주의사항
# email: str  = 필수      None이 불가함
# email: Optional[str] = 필수     None 가능
# email: Optional[str] = None        = 선택이 가능함 이렇게 써야 ( 매개변수 안 넘기면 None) None 가능
# email: str | None = None 윗줄이랑 동일한 의미
print()
print()
print()
user1 = User(name="이름1")
print(user1)
user2 = User(name="이름2", age=30, email="abc@abc.com", hobbies=["독서", "공부", "명상"])
print(user2)

print()
# 7 모델 -> dict, JSON
user3 = User(name="이름3", age=40)
print(user3.model_dump()) # dict(딕셔너리) 형태로 변환
print(user3.model_dump(exclude_unset=True)) # 직접 세팅한 값만 변환하고 세팅하지 않은 걸 제외한다. exclude_unset
print()
print(user3.model_dump_json()) # dump_json = json 형식으로 바꿔준다 / json 포맷 문자열로 변환
print()
print(user3.model_dump_json(exclude_unset=True))
user4 = User(name="이름4", age=44, email=None)
print(user4.model_dump_json(exclude_unset=True)) # email=None이라고 none을 직접 입력했지만 내가 건들였기 때문에 null이라고 출력됨

print()

# 8. json 문자열 -> 파이썬 모델
data5 = '{"name":"이름5", "age":32}' # 제이슨 형식
user5 = User.model_validate_json(data5)
print(user5)

print()
data6 = '{"name":"이름6", "age":32, "email":"qwe@qwe.com", "hobbies":["독서", "명상"]}'
user6 = User.model_validate_json(data6)
print(user6)

# 9. 값 수정, 복사
print()
user6.age = 34
print(user6)
user6.age = "abc"
print(user6)
print()
user7 = user6
user6.age = 33
print(user6, user7)

user8 = user6.model_copy() # 복사 (새객체로)
user8.age = 11

print(user6, user8)

print()
user9 = user6.model_copy(update={'name': '이름9'}) # 복사는 됐지만, 내부의 참조타입변수의 깊은 복사까지는 안 됨
print(user9)

user9.hobbies.append('낚시')
print(user6)
print(user9)

print()
user10 = user9.model_copy(deep=True) # 깊은복사
user10.hobbies.append('등산')
print(user9)
print(user10)

# 10 모델의 스키마 확인

print(Todo.model_json_schema())

'''
{
    'properties': 
    {
        'id': {'title': 'Id', 'type': 'integer'}, 'item': {'title': 'Item', 'type': 'string'}}, 'required': ['id', 'item'], 'title': 'Todo', 'type': 'object'}
'''
