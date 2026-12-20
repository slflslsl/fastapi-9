
# --------------------------------------------------
# 개념 확인
# --------------------------------------------------

# [문제 1] 아래 기능에 알맞은 HTTP 메서드를 적으세요.

# - 가계부 내역 전체 조회 : ___get_____
# - 가계부 내역 추가 : ____post____
# - 3번 내역의 내용 변경 : ___put, patch_____
# - 3번 내역 삭제 : ____delete____


# [문제 2] 아래 요청에서 3, food, {"title": "점심"} 은 각각
# 경로 매개변수, 쿼리 매개변수, 요청 바디 중 무엇인가요?

# PUT /expenses/3?category=food
# {"title": "점심"}

# - 3 : ___경로 매개변수_____
# - food : ___쿼리 매개변수_____
# - {"title": "점심"} : ___요청 바디_____


# [문제 3] 아래 모델로 1)~4) 를 만들면 성공할까요, 실패할까요?
# 성공하면 저장되는 값도 적으세요.

# class Expense(BaseModel):
# title: str
# amount: int = Field(gt=0)
# memo: str | None = None

# # 1) Expense(title="커피", amount="4500") 성공
# Expense(
#     title="커피",
#     amount=4500,
#     memo=None
# )
# # 2) Expense(title="커피", amount=0) 실패
# # 3) Expense(title="커피", amount=4500, memo=None) 성공
# Expense(
#     title="커피",
#     amount=4500,
#     memo=None
# )
# # 4) Expense(title=4500, amount=4500) 성공
# Expense(
#     title="4500",
#     amount=4500,
#     memo=None
# )


# # [문제 4] Field(gt=0) 과 Field(ge=0) 의 차이를 적으세요.
# Field(gt=0) = 0초과, Field(ge=0) 0이상

# [문제 5] FastAPI 가 요청을 검증하다가 실패하면 어떤 상태 코드를 응답하나요?
# 위 3번의 2) 처럼 바디 값이 잘못된 요청을 보냈을 때
# 응답의 detail 안에서 어떤 필드가 잘못됐는지는 어디를 보면 알 수 있나요?
# 422	요청 데이터 검증 실패
# loc


# [문제 6] 아래 두 코드의 차이를 설명하세요.
# /tags?tag=a&tag=b 로 요청하면 각각 결과가 어떻게 되나요?

# async def tags(tag: list[str] = []) -> dict: ...
# async def tags(tag: Annotated[list[str], Query()] = []) -> dict: ...

# 1) Query()가 없어서 명확하지 않음
# 2) Query()를 사용하면 리스트를 쿼리 매개변수로 받을 수 있다

#    /tags?tag=a&tag=b 
#    ["a", "b"]


# [문제 7] APIRouter 를 쓰는 이유를 적고, 라우터를 앱에 연결하는 코드를 적으세요.


# 이유: 관련된 API 경로들을 기능별로 묶어서 관리하고
#      메인 FastAPI 앱에 한 번에 연결하기 위해서 사용한다
#    + 함수 하나 하나 다 가져와서 import하고 (???) 이거 붙여야 되는 게 귀찮아서

# app.include_router(ex_router)


# # [문제 8] 아래 순서로 라우트를 만들면 /expenses/summary 요청이 어떻게 될까요?
# # 이유와 고치는 방법을 적으세요.

# @router.get("/expenses/{expense_id}")
# async def get_expense(expense_id: int) -> dict: ...

# @router.get("/expenses/summary")
# async def get_summary() -> dict: ...

# @router.get("/expenses/summary")
# async def get_summary() -> dict: ... 이게 아래에 있어서 이거랑 똑같이 입력해도 위에 있는 @router.get("/expenses/{expense_id}")
# async def get_expense(expense_id: int) -> dict: ... 이거로 인식함 아래걸 위로 주고 위에걸 아래로 주면 됨