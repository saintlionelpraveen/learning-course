"""Pydantic schemas for quiz system."""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class QuizQuestionResponse(BaseModel):
    id: int
    question_text: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    order_index: int = 0

    class Config:
        from_attributes = True


class QuizQuestionWithAnswer(QuizQuestionResponse):
    correct_option: str
    explanation: Optional[str] = None


class QuizResponse(BaseModel):
    id: int
    lesson_id: int
    title: str
    time_limit_seconds: int = 300
    pass_percentage: int = 70
    xp_reward: int = 25
    questions: List[QuizQuestionResponse] = []

    class Config:
        from_attributes = True


class QuizSubmitRequest(BaseModel):
    answers: dict  # {question_id: selected_option}
    time_taken_seconds: int = 0


class QuizResultResponse(BaseModel):
    quiz_id: int
    score: int
    total_questions: int
    percentage: int
    passed: bool
    xp_earned: int
    correct_answers: dict = {}
    explanations: dict = {}

    class Config:
        from_attributes = True


class QuizResultHistory(BaseModel):
    id: int
    quiz_id: int
    score: int
    total_questions: int
    time_taken_seconds: int
    passed: int
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True
