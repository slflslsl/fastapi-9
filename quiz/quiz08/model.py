# model.py	UserIn, UserOut 등 Pydantic 모델
from pydantic import BaseModel


# 문제1)
# 모델 3개를 만드세요.
#   - UserIn  : username(str), password(str), email(str), nickname(str, 생략 가능)  → 가입 요청 바디
#   - UserOut : username, email, nickname                                         → 응답 모델
#   - UserList: users(UserOut 리스트)

class UserIn(BaseModel):
    username: str
    password: str
    email: str
    nickname: str | None = None

class UserOut(BaseModel): # 응답
    username: str
    email: str
    nickname: str | None = None

class UserList(BaseModel): # 모음
    users: list[UserOut]
