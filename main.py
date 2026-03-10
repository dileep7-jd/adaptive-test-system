from fastapi import FastAPI
from database import questions_collection
from algorithm import select_next_question, update_ability

app = FastAPI()

ability_score = 0.5


@app.get("/")
def home():
    return {"message": "Adaptive Diagnostic Engine Running"}


@app.get("/next-question")
def get_next_question():
    global ability_score

    questions = list(questions_collection.find({}, {"_id": 0}))

    question = select_next_question(ability_score, questions)

    return question


@app.post("/submit-answer")
def submit_answer(question: dict):

    global ability_score

    user_answer = question["user_answer"]
    correct_answer = question["correct_answer"]
    difficulty = question["difficulty"]

    correct = user_answer == correct_answer

    ability_score = update_ability(ability_score, difficulty, correct)

    return {
        "correct": correct,
        "new_ability_score": ability_score
    }