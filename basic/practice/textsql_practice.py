# python textsql_practice.py
from sqlmodel import Session, create_engine, text

DATABASE_URL = "postgresql+psycopg://postgres:1234@localhost:5432/practice"

engine = create_engine(DATABASE_URL, echo=True)

with Session(engine) as session:
    result = session.exec(text("SELECT 150"))
    print(result.all())

def create_table():
    with Session(engine) as session:
        session.exec(text("""
            CREATE TABLE event_practice (
                id SERIAL PRIMARY KEY,
                title VARCHAR NOT NULL,
                location VARCHAR NOT NULL
            )
        """))

        session.commit()
        print("테이블 생성 완료!")

def insert_event():
    with Session(engine) as session:
        session.exec(text("""
            INSERT INTO event_practice (title, location)
            VALUES ('집가기일보직전', '강북')
        """))
        session.commit()
        print("데이터 저장 완료!")


if __name__ == "__main__":
    insert_event()