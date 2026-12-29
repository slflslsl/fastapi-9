# python quiz/quiz16.py
from pydantic import BaseModel, Field
from sqlmodel import Session, create_engine, text
from sqlalchemy import bindparam
DATABASE_URL = "postgresql+psycopg://postgres:1234@localhost:5432/practice"

engine = create_engine(DATABASE_URL, echo=True)

class Product(BaseModel):
    id: int
    name: str
    category: str
    price: int = Field(ge=0)
    stock: int = 0

# 문제1)
# 상품 테이블 product 를 CREATE TABLE 로 만드세요. (실행할 때마다 지우고 새로 만들기)
# - id : 자동 번호 기본키 (SERIAL)
# - name : 문자열, 필수
# - category : 문자열, 필수
# - price : 정수, 필수, 0 이상 (CHECK)
# - stock : 정수, 기본값 0
# 조회 결과를 담을 pydantic 모델 Product 도 만드세요.

# 문제2)
# 아래 상품 5개를 INSERT 문 하나와 값 리스트로 한 번에 저장하세요.
# 키보드/전자/35000/10, 마우스/전자/18000/0, 노트/문구/2000/100, 볼펜/문구/1000/250, 모니터/전자/210000/3
def setup():
    with Session(engine) as session:
        session.exec(text("DROP TABLE IF EXISTS product"))
        session.exec(text("""
            CREATE TABLE product (
                id         SERIAL PRIMARY KEY,
                name      VARCHAR NOT NULL,
                category   VARCHAR NOT NULL,
                price INTEGER NOT NULL CHECK (price >= 0),
                stock INTEGER DEFAULT 0
            )
        """))
# 키보드/전자/35000/10, 마우스/전자/18000/0, 노트/문구/2000/100, 볼펜/문구/1000/250, 모니터/전자/210000/3
        session.execute(
            text("INSERT INTO product (name, category, price, stock) VALUES (:name, :category, :price, :stock)"),
            params=[
                {"name": "키보드", "category": "전자", "price": 35000, "stock": 10},
                {"name": "마우스", "category": "전자", "price": 18000, "stock": 0},
                {"name": "노트", "category": "문구", "price": 2000, "stock": 100},
                {"name": "볼펜", "category": "문구", "price": 1000, "stock": 250},
                {"name": "모니터", "category": "전자", "price": 210000, "stock": 3},
            ],
        )
        session.commit()

# 문제3)
# 다음을 SQL 로 조회해서 출력하세요. (값은 모두 :이름 바인딩으로)
# (1) 전체 상품 이름 목록
# (2) 전자 카테고리 상품 중 가격이 20000원 이하인 상품
# (3) 재고가 0 인 상품 (품절)
# (4) 가격이 비싼 순서로 2개
# (5) 카테고리별 상품 수와 평균 가격 (GROUP BY, 평균은 반올림한 정수)

def read():
    with Session(engine) as session:

        # (1) 전체 상품 이름
        result = session.exec(text("""
                        select name
                        from product

        """)).all()
        print(result)

        # (2) 전자 카테고리 + 가격 20000 이하
        result = session.exec(text("""
                select *
                from product
                where category = :category
                and price <= :price
            """), params={"category": "전자", "price": 20000}).all()

        print(result)

        # (3) 재고 0인 상품
        result = session.exec(text("""
                select *
                from product
                where stock = :stock
            """), params={"stock": 0}).all()

        print(result)

        # (4) 가격이 비싼 순서로 2개 조회하기
        result = session.exec(text("""
                select *
                from product
                order by price DESC
                limit :limit
            """), params={"limit": 2}).all()

        print(result)


        # (5) 카테고리별 상품 수와 평균 가격
        result = session.exec(text("""
            SELECT
                category,
                COUNT(*),
                ROUND(AVG(price))
            FROM product
            GROUP BY category
        """)).all()

        print(result)
# 문제4)
# 함수 change_price(product_id, rate) 를 만드세요.
# 가격을 rate 비율만큼 올립니다. (rate=0.1 → 10% 인상, 정수로 저장)
# UPDATE ... RETURNING 으로 바뀐 상품을 받아서 출력하고, 없는 id 면 '상품이 없습니다' 를 출력하세요.

def change_price(product_id, rate):
    with Session(engine) as session:
        row = session.exec(text("""
            UPDATE product
            SET price = ROUND(price * (1 + :rate))
            WHERE id = :product_id
            RETURNING *
        """),
        params={
            "rate": rate,
            "product_id": product_id
        }).mappings().first()

        session.commit()

        if row:
            print(row)
        else:
            print("상품이 없습니다.")

# 문제5)
# 재고가 0 인 상품을 DELETE 문 하나로 모두 삭제하고, 지운 행 수와 남은 상품 수를 출력하세요.

def delete_sold_out():
    # 문제 5
    pass


if __name__ == "__main__":
    # setup()
    # read()
    change_price(1, 0.1)
    # delete_sold_out()