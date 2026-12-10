word_book = {
    "apple": "사과",
    "dog": "개",
    "book": "책",
    "water": "물",
    "school": "학교",
}

print("=== 영어 단어 퀴즈 ===")
print(f"총 {len(word_book)}문제 입니다.")

for word in word_book:
    answer = input(f"{word}는 무슨 뜻일까요? ")
    
    if answer == word_book[word]:
        print("정답입니다.")
    else:
        print(f"틀렸습니다. 정답은 {word_book[word]}입니다.")
        
print("퀴즈가 끝났어요. 수고하셨습니다.")