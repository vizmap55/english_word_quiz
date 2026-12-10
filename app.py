from flask import Flask, render_template, request
import random

app = Flask(__name__)


word_book = {
    "apple": "사과",
    "dog": "개",
    "book": "책",
    "water": "물",
    "school": "학교",
}


@app.route("/")
def home():
    return render_template("index.html", word_count=len(word_book))

@app.route("/words")
def words():
    return render_template("words.html", word_book=word_book)

@app.route("/practice", methods=["GET", "POST"])
def practice():
    if request.method == "POST":
        word = request.form["word"]
        answer = request.form["answer"]
        correct = word_book[word]
        
        if answer == correct:
            result = "정답입니다."
        else:
            result = f"틀렸습니다. 정답은 {correct}입니다."
            
        return render_template("practice_result.html", word=word,
                               answer=answer, result=result)
    
    word = random.choice(list(word_book))
    return render_template("practice.html", word=word)
    
@app.route("/about")
def about():
    return "python과 flask로 만든 영어 단어 퀴즈"

if __name__ == "__main__":
    app.run(debug=True)