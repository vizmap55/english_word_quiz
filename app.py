import random

from flask import (
    Flask,
    render_template,
    request,
    session,
    redirect,
    url_for,
)

from quiz_logic import word_book, check_answer, make_questions


app = Flask(__name__)
app.secret_key = "dev-secret-key"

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

        if check_answer(word, answer):
            result = "정답입니다."
        else:
            result = f"틀렸습니다. 정답은 {correct}입니다."

        return render_template(
            "practice_result.html", word=word, answer=answer, result=result
        )
    word = random.choice(list(word_book))
    return render_template("practice.html", word=word)


@app.route("/quiz/start")
def quiz_start():
    session["questions"] = make_questions(word_book)
    session["current"] = 0
    session["score"] = 0
    session["wrong_words"] = []
    session["round"] = 1
    
    return redirect(url_for("quiz"))


@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if "questions" not in session:
        return redirect(url_for("quiz_start"))

    questions = session["questions"]
    current = session["current"]

    if current >= len(questions):
        return redirect(url_for("quiz_result"))

    if request.method == "POST":
        word = questions[current]
        answer = request.form["answer"]

        if check_answer(word, answer):
            session["score"] = session["score"] + 1
            session["feedback"] = f"{word}: 정답입니다!"
        else:
            session["wrong_words"] = session["wrong_words"] + [word]
            session["feedback"] = f"{word}: 틀렸습니다. 정답은 '{word_book[word]}'입니다."

        session["current"] = current + 1
        return redirect(url_for("quiz"))

    feedback = session.pop("feedback", None)

    return render_template(
        "quiz.html",
        word=questions[current],
        number=current + 1,
        total=len(questions),
        round_number=session["round"],
        feedback=feedback
    )


@app.route("/quiz/result")
def quiz_result():
    if "questions" not in session:
        return redirect(url_for("quiz_start"))
    
    if session["current"] < len(session["questions"]):
        return redirect(url_for("quiz"))

    feedback = session.pop("feedback", None)

    return render_template(
        "quiz_result.html",
        round_number=session["round"],
        total=len(session["questions"]),
        score=session["score"],
        wrong_words=session["wrong_words"],
        word_book=word_book,
        feedback=feedback,
    )
    

@app.route("/quiz/next")
def quiz_next():
    if "questions" not in session:
        return redirect(url_for("quiz_start"))
    
    if session["current"] < len(session["questions"]):
        return redirect(url_for("quiz"))
    
    wrong_words = session["wrong_words"]
    if len(wrong_words) == 0:
        return redirect(url_for("quiz_result"))
    
    session["questions"] = make_questions(wrong_words)
    session["current"] = 0
    session["score"] = 0
    session["wrong_words"] = []
    session["round"] = session["round"] + 1
    
    return redirect(url_for("quiz"))


@app.route("/about")
def about():
    return "python과 flask로 만든 영어 단어 퀴즈"

if __name__ == "__main__":
    app.run(debug=True)
