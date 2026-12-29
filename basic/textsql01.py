from pydantic import BaseModel, Field, ValidationError
from sqlmodel import Session, create_engine, text

# python basic/textsql01.py 실행

# PostgreSQL DB 연결 주소
DATABASE_URL = "postgresql+psycopg://postgres:1234@localhost:5432/practice"

# 1. DB 연결 엔진 생성
engine = create_engine(DATABASE_URL, echo=True)


# 2. 테이블 생성 CREATE TABLE
def create_tables():
    with Session(engine) as session:
        session.exec(text("DROP TABLE IF EXISTS event"))

        session.exec(text("""
            CREATE TABLE event (
                id          SERIAL PRIMARY KEY,
                title       VARCHAR NOT NULL,
                image       VARCHAR NOT NULL,
                description VARCHAR NOT NULL,
                location    VARCHAR NOT NULL,
                max_people  INTEGER NOT NULL DEFAULT 10
                            CHECK (max_people >= 1)
            )
        """))

        session.commit()


# 3. 행 데이터 INSERT
def create_events():
    insert = text("""
        INSERT INTO event (title, image, description, location)
        VALUES (:title, :image, :description, :location)
        RETURNING id
    """)

    with Session(engine) as session:
        id1 = session.execute(
            insert,
            params={
                "title": "FastAPI 세미나",
                "image": "https://img.png",
                "description": "FastAPI 입문",
                "location": "Google Meet"
            }
        ).scalar_one()

        # max_people을 직접 지정하는 INSERT
        id2 = session.execute(
            text("""
                INSERT INTO event
                (title, image, description, location, max_people)
                VALUES (:title, :image, :description, :location, :max_people)
                RETURNING id
            """),
            params={
                "title": "파이썬 스터디",
                "image": "https://img2.png",
                "description": "매주 토요일",
                "location": "강남",
                "max_people": 5
            }
        ).scalar_one()

        session.commit()
        print("저장 후 id :", id1, id2)


# 4. 데이터 조회 SELECT

# 조회 결과를 담을 모델
class Event(BaseModel):
    id: int
    title: str
    image: str
    description: str
    location: str
    max_people: int = Field(default=10, ge=1)


def read_events():

    event_list:list[Event] = []
    
    with Session(engine) as session:
        result = session.exec(text("""
            SELECT id, title, image, description, location, max_people
            FROM event ORDER BY id
        """))

        for row in result.mappings():
            print(row)
            event = Event.model_validate(row)
            print(event.id, event.title, event.max_people)

            event_list.append(event)

        print(event_list)


# 검증, 예외

def validate_example():
    # 파이단틱 모델 검증시 오류
    try:
        Event(id=3, title="검증", image="", description="", location="", max_people=0)
    except ValidationError as e:
        print(e.errors()[0]["msg"])

    # db에 저장시, DB에서도 예외 발생
    # 2) DB 에 저장시, DB에서도 예외 발생
with Session(engine) as session:  # with : 끝나면 세션을 자동으로 닫는다

    try:
        session.exec(
            text("""
                INSERT INTO event (title, image, description, location, max_people)
                VALUES ('타이틀', '이미지', 'des', 'location', 0)
            """)
        )
        session.commit() # 확정
    except Exception as e: 
        session.rollback() # 복구 트랜잭션 단위로 실패할 경우 전부  취소
        print(type(e).__name__)
# 아까 `event` 테이블에 `CHECK (max_people >= 1)` 걸어둔 거라, `0` 넣으면 DB에서 체크 제약 위반 예외가 뜨는 케이스예요[cite: 10, 11]. `try/except`로 잡으려는 중이면 그 블록 안에 같이 넣으시면 돼요.

if __name__ == "__main__":
    # create_tables()
    # create_events()
    # read_events()
    validate_example()