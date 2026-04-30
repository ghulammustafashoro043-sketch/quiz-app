# app.py - Main Flask Application for Quiz App
# Run this file to start the web server

from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)

# Secret key is required for session to work
app.secret_key = "quiz_secret_key_2024"

# ─────────────────────────────────────────────
# Quiz Questions Data
# Each question has: text, 4 options, correct answer
# ─────────────────────────────────────────────
QUESTIONS = [
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Venus", "Mars", "Jupiter", "Saturn"],
        "answer": "Mars"
    },
    {
        "question": "What is the chemical symbol for Gold?",
        "options": ["Go", "Gd", "Au", "Ag"],
        "answer": "Au"
    },
    {
        "question": "Who wrote the play 'Romeo and Juliet'?",
        "options": ["Charles Dickens", "Mark Twain", "William Shakespeare", "Jane Austen"],
        "answer": "William Shakespeare"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean"],
        "answer": "Pacific Ocean"
    },
    {
        "question": "Which programming language is known as the 'language of the web'?",
        "options": ["Python", "Java", "JavaScript", "C++"],
        "answer": "JavaScript"
    },
    {
        "question": "What is the speed of light (approximately)?",
        "options": ["300,000 km/s", "150,000 km/s", "1,000,000 km/s", "30,000 km/s"],
        "answer": "300,000 km/s"
    },
    {
        "question": "Which country is home to the kangaroo?",
        "options": ["New Zealand", "South Africa", "Brazil", "Australia"],
        "answer": "Australia"
    },
    {
        "question": "What does 'HTTP' stand for?",
        "options": [
            "HyperText Transfer Protocol",
            "High Tech Transfer Protocol",
            "HyperText Transmission Program",
            "Host Transfer Text Protocol"
        ],
        "answer": "HyperText Transfer Protocol"
    },
]

# ─────────────────────────────────────────────
# ROUTE: Home Page
# ─────────────────────────────────────────────
@app.route("/")
def home():
    # Clear any previous session data when starting fresh
    session.clear()
    return render_template("index.html", total=len(QUESTIONS))


# ─────────────────────────────────────────────
# ROUTE: Quiz Page (GET = show question, POST = submit answer)
# ─────────────────────────────────────────────
@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    # Initialize session variables on first visit
    if "q_index" not in session:
        session["q_index"] = 0
        session["score"] = 0
        session["answers"] = []  # Store user's answers for result review

    if request.method == "POST":
        selected = request.form.get("answer")

        # Validate: make sure user selected an answer
        if not selected:
            q_index = session["q_index"]
            question = QUESTIONS[q_index]
            return render_template(
                "quiz.html",
                question=question,
                q_num=q_index + 1,
                total=len(QUESTIONS),
                error="⚠️ Please select an answer before continuing!"
            )

        # Check if the selected answer is correct
        q_index = session["q_index"]
        correct = QUESTIONS[q_index]["answer"]
        is_correct = selected == correct

        if is_correct:
            session["score"] += 1

        # Store this answer for the result page
        answers = session.get("answers", [])
        answers.append({
            "question": QUESTIONS[q_index]["question"],
            "selected": selected,
            "correct": correct,
            "is_correct": is_correct
        })
        session["answers"] = answers

        # Move to the next question
        session["q_index"] += 1

        # If all questions answered, go to result page
        if session["q_index"] >= len(QUESTIONS):
            return redirect(url_for("result"))

    # GET request: show the current question
    q_index = session["q_index"]

    # Safety check: redirect to result if somehow out of bounds
    if q_index >= len(QUESTIONS):
        return redirect(url_for("result"))

    question = QUESTIONS[q_index]
    return render_template(
        "quiz.html",
        question=question,
        q_num=q_index + 1,
        total=len(QUESTIONS),
        error=None
    )


# ─────────────────────────────────────────────
# ROUTE: Result Page
# ─────────────────────────────────────────────
@app.route("/result")
def result():
    score = session.get("score", 0)
    total = len(QUESTIONS)
    answers = session.get("answers", [])
    percentage = round((score / total) * 100)

    # Grade logic
    if percentage >= 90:
        grade = "🏆 Excellent!"
        grade_class = "excellent"
    elif percentage >= 70:
        grade = "🎯 Great Job!"
        grade_class = "great"
    elif percentage >= 50:
        grade = "👍 Good Effort!"
        grade_class = "good"
    else:
        grade = "📚 Keep Practicing!"
        grade_class = "poor"

    return render_template(
        "result.html",
        score=score,
        total=total,
        percentage=percentage,
        grade=grade,
        grade_class=grade_class,
        answers=answers
    )


# ─────────────────────────────────────────────
# Run the app
# ─────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
