from quiz_logic import word_book, make_questions, check_answers

word_book = {
    "apple": "사과",
    "dog": "개",
    "book": "책",
    "water": "물",
    "school": "학교",
}

print("=== 영어 단어 퀴즈 ===")

questions = list(word_book)
round_number = 1

while len(questions) > 0:
    print()
    print(f"[{round_number}회차] {len(questions)}문제")
    
    questions = make_questions(questions)
    score = 0
    wrong_words = []
    
    for word in questions:
        answer = input(f"{word}는 무슨 뜻일까요? ")
        
        if check_answers(word, answer):
            print("정답입니다.")
            score = score + 1
        else:
            print(f"틀렸습니다. 정답은 {word_book[word]}입니다.")
            wrong_words.append(word)
            
    print(f"결과: {len(questions)}문제 중 {score}개 정답")
    
    if len(wrong_words) > 0:
        print("오답 체크")
        for word in wrong_words:
            print(f"-{word}: {word_book[word]}")
        print("틀린 단어로 다시 풀어볼게요.")
        
    questions = wrong_words
    round_number = round_number + 1
    
print()
print("모두 맞혔습니다. 잘하셨어요.")
print("퀴즈가 끝났어요. 수고하셨습니다.")