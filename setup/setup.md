## 개발 환경 구축

## 1. Git 

사용자 설정
git init
git config user.name
git config user.email

# 기본 명령
git add
git commit
git push
git pull

# 브랜치 

git branch
main 브랜치 -> github repository

git clone
git merge
git push
git pull
git checkout
git checkout -b


## 2. 가상환경

fast api

실행

1. 가상환경 만들기 (fastapi-9 폴더에서)
python -m venv .venv

2. 가상환경 실행 (켜기)

windows
.venv/Scripts/activate
or
.venv\Scripts\activate

windows + gitbash
source .venv/Scripts/activate


-mac/linux
source .venv/bin/activate

*활성화된(참고하는) 파이썬 확인
which python

3. 패키지 설치 (라이브러리 기술 다운로드 설치) : 가상환경 안에서 설치
pip install 설치할 패키지

4. 설치 목록을 활용해서 설치
    1) 보유한 설치 목록을 파일로 저장
        pip freeze > requirements.txt
    2) 설치 목록을 기반으로 설치
        pip install -r requirements.txt
         or
        pip install -r theory/requirements.txt 경로에 따라 다르게

5. 가상환경 끄기
    deactivate

6. vs code 인터프리터 선택
    ctrl + shift + p -> Python : Select Interpreter -> .venv
    
    
---
pip install
pip list # 설치된 목록 확인
pip uninstall # 지우고 싶으면 지울 수 있다
