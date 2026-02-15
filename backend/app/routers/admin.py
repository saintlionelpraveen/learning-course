"""Admin API routes — CRUD for courses, modules, lessons, quizzes."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional, List
from ..database import get_db
from ..models.user import User
from ..models.course import Course, Module, Lesson
from ..models.quiz import Quiz, QuizQuestion
from ..services.auth_service import get_admin_user

router = APIRouter(prefix="/api/admin", tags=["Admin"])


# --- Schemas for admin CRUD ---
class CourseCreate(BaseModel):
    title: str
    slug: str
    description: Optional[str] = None
    icon: str = "📘"
    color: str = "#6C63FF"
    difficulty: str = "Beginner"
    estimated_hours: int = 0


class ModuleCreate(BaseModel):
    course_id: int
    title: str
    slug: str
    description: Optional[str] = None
    order_index: int = 0
    icon: str = "📖"


class LessonCreate(BaseModel):
    module_id: int
    title: str
    slug: str
    content: Optional[str] = None
    code_example: Optional[str] = None
    exercise: Optional[str] = None
    exercise_hint: Optional[str] = None
    exercise_solution: Optional[str] = None
    animation_type: str = "fade-in"
    difficulty: str = "beginner"
    xp_reward: int = 10
    order_index: int = 0


class QuestionCreate(BaseModel):
    question_text: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    correct_option: str
    explanation: Optional[str] = None
    order_index: int = 0


class QuizCreate(BaseModel):
    lesson_id: int
    title: str
    time_limit_seconds: int = 300
    pass_percentage: int = 70
    xp_reward: int = 25
    questions: List[QuestionCreate] = []


# --- Admin Stats ---
@router.get("/stats")
def admin_stats(db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    return {
        "total_users": db.query(User).count(),
        "total_courses": db.query(Course).count(),
        "total_modules": db.query(Module).count(),
        "total_lessons": db.query(Lesson).count(),
        "total_quizzes": db.query(Quiz).count(),
    }


# --- Users management ---
@router.get("/users")
def list_users(db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    users = db.query(User).order_by(User.created_at.desc()).all()
    return [
        {
            "id": u.id, "username": u.username, "email": u.email,
            "full_name": u.full_name, "is_admin": u.is_admin,
            "xp_points": u.xp_points, "level": u.level,
            "created_at": str(u.created_at),
        }
        for u in users
    ]


# --- Courses CRUD ---
@router.post("/courses")
def create_course(data: CourseCreate, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    course = Course(**data.model_dump())
    db.add(course)
    db.commit()
    db.refresh(course)
    return {"id": course.id, "message": "Course created"}


@router.delete("/courses/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    db.delete(course)
    db.commit()
    return {"message": "Course deleted"}


# --- Modules CRUD ---
@router.post("/modules")
def create_module(data: ModuleCreate, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    module = Module(**data.model_dump())
    db.add(module)
    db.commit()
    db.refresh(module)
    return {"id": module.id, "message": "Module created"}


@router.delete("/modules/{module_id}")
def delete_module(module_id: int, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    module = db.query(Module).filter(Module.id == module_id).first()
    if not module:
        raise HTTPException(status_code=404, detail="Module not found")
    db.delete(module)
    db.commit()
    return {"message": "Module deleted"}


# --- Lessons CRUD ---
@router.post("/lessons")
def create_lesson(data: LessonCreate, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    lesson = Lesson(**data.model_dump())
    db.add(lesson)
    db.commit()
    db.refresh(lesson)
    return {"id": lesson.id, "message": "Lesson created"}


@router.delete("/lessons/{lesson_id}")
def delete_lesson(lesson_id: int, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
    db.delete(lesson)
    db.commit()
    return {"message": "Lesson deleted"}


# --- Quizzes CRUD ---
@router.post("/quizzes")
def create_quiz(data: QuizCreate, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    quiz = Quiz(
        lesson_id=data.lesson_id,
        title=data.title,
        time_limit_seconds=data.time_limit_seconds,
        pass_percentage=data.pass_percentage,
        xp_reward=data.xp_reward,
    )
    db.add(quiz)
    db.commit()
    db.refresh(quiz)

    for q in data.questions:
        question = QuizQuestion(quiz_id=quiz.id, **q.model_dump())
        db.add(question)
    db.commit()
    return {"id": quiz.id, "message": "Quiz created"}


@router.delete("/quizzes/{quiz_id}")
def delete_quiz(quiz_id: int, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")
    db.delete(quiz)
    db.commit()
    return {"message": "Quiz deleted"}
