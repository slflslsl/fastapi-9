#models/events.py
# 이벤트 처리와 관련된 모델을 모아두고 쓰기 위해서 폴더에 파일로 나눠가지고 가지고 있는거
from pydantic import BaseModel
class Event(BaseModel):
    id: int
    title: str              # 이벤트 제목
    image: str              # 이미지 주소
    description: str        # 설명
    tags: list[str]         # 태그 목록
    location: str           # 장소 (온라인이면 Google Meet, Zoom ...)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 1,
                    "title": "FastAPI Book Launch",
                    "image": "https://linktomyimage.com/image.png",
                    "description": "We will be discussing the contents of the FastAPI book in this event. Ensure to come with your own copy to win gifts!",
                    "tags": ["python", "fastapi", "book", "launch"],
                    "location": "Google Meet",
                }
            ]
        }
    }

# 수정할 때 받을 모델 EventUpdate를 만드세요.
# - title, image, description, tags, location 모두 생략 가능 (Optional, 기본값 None)
# - 바꾸고 싶은 값만 보내면 그 값만 바뀌게 할 것

class EventUpdate(BaseModel):
    title: str | None = None         # 이벤트 제목
    image: str | None = None              # 이미지 주소
    description: str | None = None        # 설명
    tags: list[str] | None = None         # 태그 목록
    location: str | None = None           # 장소 (온라인이면 Google Meet, Zoom ...)


