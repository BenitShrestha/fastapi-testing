# app/models.py
from pydantic import BaseModel
from typing import List, Dict

class QuizAnswers(BaseModel):
    biology: List[str]
    physics: List[str]
    chemistry: List[str]

class QuizResult(BaseModel):
    biology: int
    physics: int
    chemistry: int
