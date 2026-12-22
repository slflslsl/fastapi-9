# user.py	회원 CRUD API 라우터
# fastapi-9 폴더로 이동해서 uvicorn quiz.quiz08.api:app --reload 입력

from fastapi import APIRouter
from .model import UserIn, UserOut, UserList
from fastapi import HTTPException

user_router = APIRouter()

users = []

# 문제2)
# POST /users : UserIn 으로 받아서 users 리스트에 저장하고,
# 상태 코드 201 로 저장한 회원을 응답하세요. 응답 모델은 UserOut (password 가 빠지는지 확인)

@user_router.post("/users", status_code=201, response_model=UserOut)
def post_user(new_user: UserIn) -> UserOut:
    users.append(new_user)
    return new_user

# 문제3)
# GET /users : 전체 회원을 UserList 응답 모델로 응답하세요.
# 응답구조: 

# {
#   "users": [
#     {
#       "username": "철수",
#       "email": "a@test.com",
#       "nickname": null
#     }
#   ]
# }

@user_router.get("/users", response_model=UserList)
def get_user():
    return {"users": users}


# 문제4)
# GET /users/{username} : 회원 한 명을 UserOut 으로 응답하세요.
# nickname 을 넣지 않은 회원은 
# 응답에 nickname 이 아예 나오지 않게 하세요. (response_model_exclude_unset)
@user_router.get(
    "/users/{username}",
    response_model=UserOut,
    response_model_exclude_unset=True
)
def get_one(username: str):
    result = [gizon_user for gizon_user in users if gizon_user.username == username]
    if not result:
        raise HTTPException(status_code=404, detail="회원을 찾을 수 없습니다.")
    return result[0]

# 문제5)
# GET /users/{username}/summary : 반환 타입 표기(-> 모델) 방식으로
# {"username": ..., "email_domain": "example.com"} 모양의
# UserSummary 모델을 응답하세요.
