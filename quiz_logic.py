import random

word_book = {
    "apple": "사과",
    "dog": "개",
    "book": "책",
    "water": "물",
    "school": "학교"
}

def make_questions(words):
    questions = list(words)
    random.shuffle(questions)
    return questions

def check_answer(word, answer):
    return answer.strip() == word_book[word]