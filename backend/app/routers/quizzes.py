"""Quiz API routes — get quizzes, submit answers, view results."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.quiz import Quiz, QuizQuestion, QuizResult
from ..models.user import User
from ..schemas.quiz import QuizResponse, QuizQuestionResponse, QuizSubmitRequest, QuizResultResponse, QuizResultHistory
from ..services.auth_service import get_current_user
from typing import List

router = APIRouter(prefix="/api/quizzes", tags=["Quizzes"])


@router.get("/lesson/{lesson_id}", response_model=QuizResponse)
def get_quiz_for_lesson(lesson_id: int, db: Session = Depends(get_db)):
    """Get quiz for a specific lesson (without correct answers)."""
    quiz = db.query(Quiz).filter(Quiz.lesson_id == lesson_id).first()
    if not quiz:
        raise HTTPException(status_code=404, detail="No quiz found for this lesson")

    resp = QuizResponse.model_validate(quiz)
    questions = db.query(QuizQuestion).filter(QuizQuestion.quiz_id == quiz.id).order_by(QuizQuestion.order_index).all()
    resp.questions = [QuizQuestionResponse.model_validate(q) for q in questions]
    return resp


@router.post("/{quiz_id}/submit", response_model=QuizResultResponse)
def submit_quiz(quiz_id: int, submission: QuizSubmitRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Submit quiz answers and get results."""
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")

    questions = db.query(QuizQuestion).filter(QuizQuestion.quiz_id == quiz_id).all()
    total = len(questions)
    score = 0
    correct_answers = {}
    explanations = {}

    for q in questions:
        correct_answers[str(q.id)] = q.correct_option
        if q.explanation:
            explanations[str(q.id)] = q.explanation
        user_answer = submission.answers.get(str(q.id), "")
        if user_answer.lower() == q.correct_option.lower():
            score += 1

    percentage = int((score / total * 100) if total > 0 else 0)
    passed = percentage >= quiz.pass_percentage
    xp_earned = quiz.xp_reward if passed else int(quiz.xp_reward * 0.25)

    # Save result
    result = QuizResult(
        user_id=current_user.id,
        quiz_id=quiz_id,
        score=score,
        total_questions=total,
        time_taken_seconds=submission.time_taken_seconds,
        passed=1 if passed else 0,
    )
    db.add(result)

    # Update user XP
    current_user.xp_points += xp_earned
    current_user.level = (current_user.xp_points // 100) + 1
    db.commit()

    return QuizResultResponse(
        quiz_id=quiz_id,
        score=score,
        total_questions=total,
        percentage=percentage,
        passed=passed,
        xp_earned=xp_earned,
        correct_answers=correct_answers,
        explanations=explanations,
    )


@router.get("/history", response_model=List[QuizResultHistory])
def get_quiz_history(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Get quiz result history for the current user."""
    results = db.query(QuizResult).filter(QuizResult.user_id == current_user.id).order_by(QuizResult.completed_at.desc()).limit(20).all()
    return [QuizResultHistory.model_validate(r) for r in results]
