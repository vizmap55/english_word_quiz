import random

word_book = {
    "apple": "사과",
    "dog": "개",
    "book": "책",
    "water": "물",
    "school": "학교",
}

print("=== 영어 단어 퀴즈 ===")
print(f"총 {len(word_book)}문제 입니다.")

score = 0
wrong_words = []

questions = list(word_book)
random.shuffle(questions)

for word in questions:
    answer = input(f"{word}는 무슨 뜻일까요? ")
    
    if answer == word_book[word]:
        print("정답입니다.")
        score = score + 1
    else:
        print(f"틀렸습니다. 정답은 {word_book[word]}입니다.")
        wrong_words.append(word)
        
print(f"결과: {len(word_book)}문제 중 {score}개 정답!")

if len(wrong_words) > 0:
    print("오답 체크")
    for word in wrong_words:
        print(f"-{word}: {word_book[word]}")
else:
    print("모두 맞혔군요! 잘하셨어요.")

print("퀴즈가 끝났어요. 수고하셨습니다.")