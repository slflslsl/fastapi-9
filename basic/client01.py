
import httpx
import requests
# python basic/client01.py
# FastAPI 서버 주소
BASE_URL = 'http://127.0.0.1:8000'


# 1. POST 요청 - Todo 추가
res = requests.post(
    f'{BASE_URL}/todo',
    json={'id': 1, 'item': 'requests post 추가'}
)
print("POST :", res.status_code, res.json())


res = requests.post(
    f'{BASE_URL}/todo',
    json={'id': 2, 'item': '두번째 추가 요청'}
)
print("POST :", res.status_code, res.json())


# 2. GET 요청 - Todo 전체 조회
res = requests.get(f'{BASE_URL}/todo')
print("GET :", res.status_code, res.json())

# todos 목록에서 하나씩 꺼내 출력
for todo in res.json()['todos']:
    print(todo)


# 3. GET 요청 - Todo 단건 조회
res = requests.get(f'{BASE_URL}/todo/1')
print("GET 단건 :", res.status_code, res.json())


# 4. GET 요청 - 쿼리 매개변수 전달
res = requests.get(
    f'{BASE_URL}/todo/1',
    params={'detail': 'true'}
)
print("GET params :", res.status_code, res.json())


# 5. GET 요청 - skip, limit 쿼리 매개변수 예시
# GET : 쿼리 매개변수
requests.get(
    f'{BASE_URL}/todo/1',
    params={'detail': 'true'}
)

# skip, limit 예시
# requests.get(
#     f'{BASE_URL}/todo',
#     params={'skip': 5, 'limit': 10}
# )

# GET : 조회 요청 -> 응답 JSON -> res.json() 변환
res = requests.get(f'{BASE_URL}/todo')
print("GET :", res.status_code, res.json())
for todo in res.json()['todos']:  # {'todos': [{'id': 1, 'item': ...}]}
    #print(todo)
    print(todo['id'], todo['item'])


# GET 쿼리 매개변수    params=dict
#               http://127.0.0.1:8000/todo?detail=true
res = requests.get(f'{BASE_URL}/todo/1', params={'detail': 'true'})
#requests.get(f'{BASE_URL}/todo/1', params={'skip':5, 'limit':10})
#               http://127.0.0.1:8000/todo?skip=5&limit=10
print("GET : ", res.url, res.json())


# PUT 업데이트
res = requests.put(f'{BASE_URL}/todo/1', json={'item': 'requests put 수정'})
print('PUT : ', res.status_code, res.json())

# 실패
res = requests.post(f'{BASE_URL}/todo', json={"id: ": "abc"})
print("POST: ", res.status_code, res.json())
print(res.json()['detail'][0]['type'])
print(res.json()['detail'][0]['msg'])

# delete
res = requests.delete(f'{BASE_URL}/todo/2')
print("DELETE:", res.status_code, res.json())

# 2. httpx 요청을 수행하는 기능 

res = httpx.get(f'{BASE_URL}/todo')
print("httpx GET: ", res.status_code, res.json())

# 동일 주소로 여러번 요청 httpx base_url
with httpx.Client(base_url=BASE_URL) as client:
    client.post('/todo', json={'id':3, 'item': 'httpx추가'})
    res = client.get("/todo/3")
    print(res.json())
    client.delete("/todo/3")
    res = client.get("/todo/3")
    print(res.json())

