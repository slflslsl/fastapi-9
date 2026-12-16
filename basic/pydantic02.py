
from pydantic import BaseModel, ValidationError, Field, EmailStr, field_validator
from typing import Optional

# ==========================================
# 1. 중첩 모델
# ==========================================

# 내부 모델
class Item(BaseModel):
    item: str
    status: str


# 내부 모델을 포함하는 중첩 모델
class Todo(BaseModel):
    id: int
    item: Item


# 객체 생성
todo1 = Todo(
    id=1,
    item={'item': '중첩아이템1', 'status': '완료'}
)

print(todo1)
print(todo1.item.item)
print(todo1.item.status)

print(todo1.model_dump())
print(todo1.model_dump_json())


# 필수 항목 누락 시 검증 실패
try:
    todo2 = Todo(
        id=2,
        item={'item': '중첩아이템2'}
    )
except ValidationError as e:
    print(e.errors()[0]['loc'])
    print(e.errors()[0]['type'])
    print(e.errors()[0]['msg'])


# ==========================================
# 2. 리스트 안의 모델
# ==========================================

class Address(BaseModel):
    city: str
    zipcode: str


class Member(BaseModel):
    name: str
    addresses: list[Address] = Field(default_factory=list)


print()

m1 = Member(
    name='가나다',
    addresses=[
        {'city': '서울', 'zipcode': '12345'},
        {'city': '대전', 'zipcode': '12345'}
    ]
)

print(m1)
print(m1.addresses[0].city)
print(m1.addresses[1].zipcode)


# ==========================================
# 3. 필드 검증
# ==========================================

# Field : 기본값 + 검증조건 + 문서설명
#
# gt : greater than (초과)
# ge : greater than or equal (이상)
# lt : less than (미만)
# le : less than or equal (이하)
#
# min_length : 최소 글자 수
# max_length : 최대 글자 수

class Product(BaseModel):
    # 상품 이름: 1~10글자
    name: str = Field(
        min_length=1,
        max_length=10,
        description="상품 이름 항목"
    )

    # 가격: 0보다 커야 함
    price: int = Field(
        gt=0,
        description='가격 (0보다 큼)'
    )

    # 재고: 0 이상, 기본값 0
    stock: int = Field(
        default=0,
        ge=0,
        description="0이상. 기본값 0 재고"
    )

    # 태그: 기본값은 빈 리스트
    tags: list[str] = Field(default_factory=list)


# 객체 생성
p1 = Product(name="물티슈", price=500)

print()
print(p1)


# 검증 실패 테스트
try:
    p2 = Product(name="", price=-2000)
except ValidationError as e:
    print("검증실패")

    for err in e.errors():
        print(err['loc'], err['type'], err['msg'])


# ==========================================
# 4. EmailStr : 이메일 형식 검증
# ==========================================

class SignUp(BaseModel):
    email: EmailStr
    password: str = Field(min_length=4)
    nickname: str | None = None


# 정상적인 회원가입 데이터
signup1 = SignUp(
    email="test@example.com",
    password="1234",
    nickname="홍길동"
)

print()
print(signup1)


# 이메일 형식 검증 실패
try:
    signup2 = SignUp(
        email="잘못된이메일",
        password="1234"
    )
except ValidationError as e:
    print("회원가입 검증실패")

    for err in e.errors():
        print(err['loc'], err['type'], err['msg'])

# 5. field_validator 직접 검증 규칙 만들기

class Score(BaseModel):
    name: str
    score: int

    @field_validator('score')
    @classmethod 
    def check_score(cls, value: int) -> int:
        if not (0 <= value <= 100):
            raise ValueError('점수는 0~100사이')
        return value

    @field_validator('name')
    @classmethod
    def strip_name(cls, value:str) -> str:
        return value.strip()  # 요청으로 들어온 값에 대해 검증하면서 동시에 공백제거하면서 반환하는 것

print(Score(name='이름이름', score=90))
print(Score(name=' 이름이름 ', score=90))
# print()
# print(Score(name=' 이름이름 ', score=150))

print()
# 6. 모델 상속
class TodoBase(BaseModel): # item
    item: str

class TodoCreate(TodoBase): # time
    pass

class TodoOut(TodoBase): # item 타입 + id 
    id : int

print(TodoOut(id=1, item='abc'))