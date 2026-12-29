from fastapi import APIRouter, HTTPException, status
from models.users import User, UserSignIn, UserOut
from models.users import Event

user_router = APIRouter()
# user_router = APIRouter(prefix="user", tags=["User"]) # 여기다 만들어도 됨 선택

users = {} # {email: User}

@user_router.post("/signup")
def signup_new_user(data: User) -> dict:
    # 동일 사용자가 존재하면 중복 가입을 쳐낸다 키값을 통해서 동일한 아이디가 있는가 판단하려고 하는 것
    if data.email in users:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="이미 가입된 이메일입니다.")

    users[data.email] = data  # email(key) = User(data)
    return {"message": "가입 성공"}

@user_router.post("/signin")
def signin_user(user: UserSignIn) -> dict:
    # 이메일 존재 여부
    if user.email not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="존재하지 않는 사용자입니다.")

    # 비밀번호 일치 여부 판단
    # db 역할 users -> User -> password == 요청정보 user -> password
    if users[user.email].password != user.password:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="잘못된 로그인 정보입니다."
        )
        
    return {"message": "로그인 성공"}

@user_router.get("/", response_model=list[UserOut])
def get_all_user():

    return list(users.values())

@user_router.get("/{email}/events")
def get_user_events(email: str) -> list[Event]: # | None:
    if email not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
            detail="존재하지 않는 사용자입니다.")

    # if users[email].events is None:
    #     users[email].events = []
    return users[email].events or []


