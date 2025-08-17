# app/main.py
from fastapi import FastAPI
from app.models import QuizAnswers, QuizResult
from app.quiz_logic import calculate_scores

app = FastAPI(title="Simple Quiz API")

# --- Root endpoint ---
@app.get("/")
def root():
    return {"message": "Simple Quiz API is running!"}

# --- Quiz endpoint ---
@app.post("/submit-quiz", response_model=QuizResult)
def submit_quiz(answers: QuizAnswers):
    scores = calculate_scores(answers.dict())
    return scores
