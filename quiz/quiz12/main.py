from pathlib import Path
from typing import Optional
from fastapi import FastAPI, HTTPException, Request, status
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")

movies = [
    {
        "id": 1,
        "title": "Inception",
        "genre": "액션",
        "rating": 9.2,
        "year": 2010,
        "actors": ["디카프리오", "조셉 고든 레빗"],
        "story": "꿈속의 꿈으로 들어가 생각을 훔치는 특수 요원들의 이야기"
    },
    {
        "id": 2,
        "title": "Top Gun Maverick",
        "genre": "액션",
        "rating": 9.0,
        "year": 2022,
        "actors": ["톰 크루즈", "마일즈 텔러"],
        "story": "전설적인 파일럿 매버릭이 후배들을 가르치며 불가능한 임무에 도전한다"
    },
    {
        "id": 3,
        "title": "About Time",
        "genre": "드라마",
        "rating": 8.8,
        "year": 2013,
        "actors": ["도널 글리슨", "레이첼 맥아담스"],
        "story": "시간을 되돌리는 능력을 가진 남자가 진짜 행복의 의미를 깨닫는 이야기"
    },
    {
        "id": 4,
        "title": "The Whale",
        "genre": "드라마",
        "rating": 8.5,
        "year": 2022,
        "actors": ["브렌든 프레이저"],
        "story": "세상과 단절된 채 살아가던 남자가 딸과의 관계를 회복하려 한다"
    },
]


@app.get("/")
async def index(request: Request, genre: Optional[str] = None):

    if genre is None:
        return templates.TemplateResponse(
            request,
            "index.html",
            {"movies": movies, "genre": genre}
        )

    # 해당 장르의 영화만 걸러내기
    result = [movie for movie in movies if movie["genre"] == genre]

    return templates.TemplateResponse(
        request,
        "index.html",
        {"movies": result, "genre": genre}
    )


@app.get("/movies/{movie_id}")
async def detail(request: Request, movie_id: int):

    for movie in movies:
        if movie["id"] == movie_id:
            return templates.TemplateResponse(
                request,
                "detail.html",
                {"movie": movie}
            )

    # 반복문을 다 돌았는데도 못 찾았을 때
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="영화가 없습니다."
    )