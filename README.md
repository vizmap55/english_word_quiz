# 영어 단어 퀴즈

Python과 Flask로 만든 영어 단어 퀴즈입니다.
단어를 랜덤 순서로 출제하고, 틀린 단어는 모두 맞힐 때까지 다시 출제합니다.

## 주요 기능

- [x] 랜덤 순서로 문제 출제
- [x] 자동 채점과 점수 표시 (앞뒤 공백은 무시)
- [x] 틀린 단어 오답 노트
- [x] 틀린 단어만 모아 다음 회차에 다시 출제
- [x] 웹 버전(Flask)과 콘솔 버전 제공

## 기술 스택

- Python 3.13
- Flask 3.1
- HTML, CSS (Jinja 템플릿)

## 실행 방법

```bash
git clone https://github.com/vizmap55/english_word_quiz.git
cd english_word_quiz

python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

python app.py
python cli.py
```

## 폴더 구조

```
english_word_quiz/
├── app.py            # Flask 웹 서버
├── cli.py            # 콘솔 버전
├── quiz_logic.py     # 단어장과 공통 로직 (출제, 채점)
├── templates/        # HTML 화면
└── static/css/       # 스타일
```