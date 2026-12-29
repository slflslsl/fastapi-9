from fastapi import APIRouter, HTTPException, status
from models.events import Event, EventUpdate

event_router = APIRouter()

events: list[Event] = []


@event_router.get("/")
def get_all_events() -> list[Event]:
    return events


@event_router.get("/{id}")
def get_event(id: int) -> Event:
    for event in events:
        if event.id == id:
            return event

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="이벤트가 존재하지 않습니다."
    )


# 문제 3) 같은 id의 이벤트가 이미 있으면 409 응답
@event_router.post("/new", status_code=status.HTTP_201_CREATED)
def create_event(event: Event) -> dict:
    for gizon_event in events:
        if gizon_event.id == event.id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="이미 존재하는 이벤트입니다."
            )

    events.append(event)
    return {"message": "이벤트 등록 성공"}


@event_router.delete("/{id}")
def delete_event(id: int) -> dict:
    for event in events:
        if event.id == id:
            events.remove(event)
            return {"message": "이벤트 삭제 성공"}

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="이벤트가 존재하지 않습니다."
    )


@event_router.delete("/")
def delete_all_evnets() -> dict:
    events.clear()
    return {"message": "이벤트 전체 삭제 성공"}


@event_router.put("/{id}")
def put_bubun_sujung(id: int, body: EventUpdate):
    dict_body = body.model_dump(exclude_unset=True)

    for event in events:
        if event.id == id:
            for key, value in dict_body.items():
                setattr(event, key, value)

            return event

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="없는 ID입니다."
    )