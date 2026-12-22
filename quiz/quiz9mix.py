
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

accounts = {
    "hong": 10000,
    "kim": 5000
}


class Account(BaseModel):
    owner: str
    balance: int


class Transfer(BaseModel):
    sender: str
    receiver: str
    amount: int


# 사용자 정의 예외
class InsufficientBalanceError(Exception):
    def __init__(self, balance, requested):
        self.balance = balance
        self.requested = requested


# 예외 처리기
@app.exception_handler(InsufficientBalanceError)
async def insufficient_balance_handler(request, exc):
    return JSONResponse(
        status_code=400,
        content={
            "error": "INSUFFICIENT_BALANCE",
            "balance": exc.balance,
            "requested": exc.requested
        }
    )


# 계좌 확인 공통 함수
def get_account(owner):
    if owner not in accounts:
        raise HTTPException(404, detail="계좌가 없습니다")
    return accounts[owner]


# 출금 공통 함수
def withdraw(owner, amount):
    balance = get_account(owner)

    if amount <= 0:
        raise HTTPException(400, detail="출금액은 0보다 커야 합니다")

    if amount > balance:
        raise InsufficientBalanceError(balance, amount)

    accounts[owner] -= amount


# 문제1: 잔액 조회
@app.get("/accounts/{owner}")
def get_balance(owner: str):
    return {
        "owner": owner,
        "balance": get_account(owner)
    }


# 문제2: 계좌 생성
@app.post("/accounts", status_code=201)
def create_account(account: Account):
    if account.owner in accounts:
        raise HTTPException(409, detail="이미 있는 계좌입니다")

    accounts[account.owner] = account.balance
    return {"message": "계좌 생성 완료"}


# 문제3: 출금
@app.post("/accounts/{owner}/withdraw")
def withdraw_account(owner: str, amount: int):
    withdraw(owner, amount)
    return {"owner": owner, "balance": accounts[owner]}


# 문제4: 이체
@app.post("/transfer")
def transfer(data: Transfer):
    withdraw(data.sender, data.amount)

    get_account(data.receiver)
    accounts[data.receiver] += data.amount

    return {
        "message": "이체 완료",
        "sender_balance": accounts[data.sender],
        "receiver_balance": accounts[data.receiver]
    }
