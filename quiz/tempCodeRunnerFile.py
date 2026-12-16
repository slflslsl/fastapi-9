try:
    book = Book(
        title= "파이썬 코딩 도장",
        author= "남재윤",
        price= -1000
    )
except ValidationError as e:
    for error in e.errors:
        print("필드이름: ", error["loc"])
        print("오류이름: ", error["msg"])