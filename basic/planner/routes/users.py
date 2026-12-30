from fastapi import APIRouter, HTTPException, status, Depends
from models.users import User, UserSignIn, UserCreate
from typing import Annotated
from sqlmodel import Session
from database.connection import get_session
from repositories import users as user_repositoy


user_router = APIRouter()
# user_router = APIRouter(prefix="user", tags=["User"]) # 여기다 만들어도 됨 선택

# users = {} # {email: User}
SessionDep = Annotated[Session, Depends(get_session)]


@user_router.post("/signup", status_code=status.HTTP_201_CREATED)
def signup_new_user(data: UserCreate, session: SessionDep) -> dict:
    # 동일 사용자가 존재하면 중복 가입을 쳐낸다 키값을 통해서 동일한 아이디가 있는가 판단하려고 하는 것

    user_exist = user_repositoy.get_user_by_email(session, data.email)
    if user_exist:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="이미 가입된 이메일입니다.")

    user_repositoy.create_user(session, data.email, data.password)
    # 가입된 user 정보 (선택)
    return {"message": "가입 성공"}

@user_router.post("/signin")
def signin_user(user: UserSignIn, session:SessionDep) -> dict:
    
    # 이메일 존재 여부
    user_exist = user_repositoy.get_user_by_email(session, user.email)
    if user_exist is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="존재하지 않는 사용자입니다.")

    # 비밀번호 일치 여부 판단
    if user_exist.password != user.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="잘못된 로그인 정보입니다."
        )
        
    return {"message": "로그인 성공"}
        