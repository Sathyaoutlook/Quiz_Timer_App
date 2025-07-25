from flask import Flask, render_template, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///quiz.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class QuizQuestion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.String(200), nullable=False)
    option_a = db.Column(db.String(100), nullable=False)
    option_b = db.Column(db.String(100), nullable=False)
    option_c = db.Column(db.String(100), nullable=False)
    option_d = db.Column(db.String(100), nullable=False)

quiz_start = datetime.now()
quiz_duration = timedelta(seconds=60)

@app.route("/")
def index():
    questions = QuizQuestion.query.all()
    return render_template("quiz.html", questions=questions)

@app.route("/api/timer")
def timer():
    now = datetime.now()
    remaining = quiz_start + quiz_duration - now
    seconds = max(0, int(remaining.total_seconds()))
    return jsonify({"remaining": seconds})

@app.route("/submit", methods=["POST"])
def submit():
    return "Submitted"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        if QuizQuestion.query.count() == 0:
            db.session.add_all([
                QuizQuestion(
                    question="What is the capital of France?",
                    option_a="Berlin",
                    option_b="London",
                    option_c="Paris",
                    option_d="Madrid"
                ),
                QuizQuestion(
                    question="Which is the largest ocean?",
                    option_a="Indian",
                    option_b="Arctic",
                    option_c="Atlantic",
                    option_d="Pacific"
                )
            ])
            db.session.commit()
    app.run(debug=True)