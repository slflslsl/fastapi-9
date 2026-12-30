# 사용자에 대한 정보를 담는 곳
from sqlmodel import SQLModel
from pydantic import BaseModel, EmailStr
from models.events import Event #외부 파일에서 모델

# users 테이블의 한 행 데이터 담당
class User(SQLModel):
    id: int
    email: str
    password: str

# 회원가입에 사용 (회원가입 요청시 이메일 형식을 검증하기 위해서 따로 이메일str을 써줌)
class UserCreate(SQLModel):
    email: EmailStr
    password: str

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"email": "fastapi@packt.com", "password": "strong!!!"}
            ]
        }
    }


# 로그인에 사용
class UserSignIn(BaseModel):
    email: EmailStr
    password: str

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"email": "fastapi@packt.com", "password": "strong!!!"}
            ]
        }
    }