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


