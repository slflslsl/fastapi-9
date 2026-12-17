# 각 문제의 # TODO 부분을 채운 뒤 실행해서 결과를 확인하세요.


from pydantic import BaseModel, Field, ValidationError


# ------------------------------------------------------------
# 문제 1. 모델 리스트가 들어간 중첩 모델
# ------------------------------------------------------------
# Song, Playlist 모델을 만드세요.
# Song : title(문자열, 1글자 이상), seconds(정수, 1 이상)
# Playlist : name(문자열), owner(문자열), songs(Song 리스트, 기본값 빈 리스트)

# 1-1) playlist_data 로 Playlist 를 만들고
# 곡 수와 전체 재생 시간을 "3곡, 12분 5초" 형태로 출력하세요.

# 1-2) 두 번째 곡의 seconds 를 0 으로 바꿔서 만들 때 오류의 loc 를 출력하세요.
# 리스트 안의 모델에서 오류가 나면 loc 에 무엇이 들어가는지 확인합니다.
class Song(BaseModel):
    title: str = Field(min_length=1)
    seconds: int = Field(ge=1)

class Playlist(BaseModel):
    name: str
    owner: str
    songs: list[Song] = []

playlist_data = {
"name": "출근길",
"owner": "kim",
"songs": [
{"title": "봄날", "seconds": 274},
{"title": "밤편지", "seconds": 253},
{"title": "Dynamite", "seconds": 198},
],
}


playlist = Playlist(**playlist_data)

songs_su = 0

for song in playlist.songs:
    songs_su += 1
print(f'곡수 : {songs_su}곡')

# 곡 수와 전체 재생 시간을 "3곡, 12분 5초" 형태로 출력하세요.
total_seconds = 0
for song in playlist.songs:
    total_seconds += song.seconds
print(total_seconds)

minute = total_seconds // 60
second = total_seconds % 60

print(f'{minute}분 {second}초')
# 1-2) 두 번째 곡의 seconds 를 0 으로 바꿔서 만들 때 오류의 loc 를 출력하세요.
# 리스트 안의 모델에서 오류가 나면 loc 에 무엇이 들어가는지 확인합니다.

bad_data = playlist_data.copy()

bad_data["songs"][1]["seconds"] = 0

print()

try:
    bad_playlist =Playlist(**bad_data)
except ValidationError as e:
    for error in e.errors():
        print(error["loc"])

print()

s = [1,2,3]
print(*s)

d = {"개미": "곤충", "하마": "동물"}
print(*d.items())

for key, value in d.items():
    print(f'{key}: {value}', end='\n')

print()



# ------------------------------------------------------------
# 문제 2. JSON 문자열로 모델 만들기
# ------------------------------------------------------------
# Reservation 모델을 만드세요.
# - customer : 문자열, 필수
# - people : 정수, 1 이상 8 이하
# - menus : 문자열 리스트, 최소 1개 이상 (Field 의 min_length 사용)
# - memo : 문자열 또는 None, 기본값 None
# 2-1) json_text 를 model_validate_json 으로 Reservation 객체로 만들고 출력하세요.
# 2-2) 2-1 객체를 memo 처럼 값이 None 인 필드는 빼고 dict 로 출력하세요.
# (model_dump 의 exclude_none)
# 2-3) bad_json 으로 만들 때 발생하는 오류를
# "필드이름 : 메시지" 형태로 모두 출력하세요.

json_text = '{"customer": "박지성", "people": "4", "menus": ["김치찌개", "제육볶음"]}'

bad_json = '{"customer": "박지성", "people": 10, "menus": []}'

class Reservation(BaseModel):
    customer: str
    people: int = Field(ge=1, le=8)
    menus:list[str] = Field(min_length=1)
    memo: str | None =None # Optional[str] = None

reservation = Reservation.model_validate_json(json_text)
print(reservation)

print(reservation.model_dump(exclude_unset=True)) # model_dump = 딕셔너리로 바꾸는 것이고, exclude_unset=True는 None 뺴고 출력하는 기능
print(reservation.model_dump(exclude_none=True))

try:
    reservation2 = Reservation.model_validate_json(bad_json)
except ValidationError as e:
    print()
    print("검증실패 : ", e.error_count(), '개')
    for error in e.errors():
        print(' ', error["loc"], error['msg'])



