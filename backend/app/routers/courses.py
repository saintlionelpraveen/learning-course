"""Course, module, and lesson API routes."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from ..database import get_db
from ..models.course import Course, Module, Lesson
from ..models.progress import UserProgress
from ..models.user import User
from ..schemas.course import CourseBrief, CourseResponse, ModuleBrief, ModuleResponse, LessonResponse, LessonBrief
from ..services.auth_service import get_current_user

router = APIRouter(prefix="/api/courses", tags=["Courses"])


@router.get("/", response_model=List[CourseBrief])
def list_courses(db: Session = Depends(get_db)):
    """List all courses (public, no progress)."""
    courses = db.query(Course).all()
    result = []
    for course in courses:
        brief = CourseBrief.model_validate(course)
        result.append(brief)
    return result


@router.get("/with-progress", response_model=List[CourseBrief])
def list_courses_with_progress(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """List all courses with progress for the current user."""
    courses = db.query(Course).all()
    result = []
    for course in courses:
        brief = CourseBrief.model_validate(course)
        total = db.query(Lesson).join(Module).filter(Module.course_id == course.id).count()
        completed = (
            db.query(UserProgress)
            .join(Lesson)
            .join(Module)
            .filter(Module.course_id == course.id, UserProgress.user_id == current_user.id, UserProgress.completed == 1)
            .count()
        )
        brief.progress_percent = int((completed / total * 100) if total > 0 else 0)
        result.append(brief)
    return result


@router.get("/{course_slug}", response_model=CourseResponse)
def get_course(course_slug: str, db: Session = Depends(get_db)):
    """Get a single course with its modules."""
    course = db.query(Course).filter(Course.slug == course_slug).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    resp = CourseResponse.model_validate(course)
    modules = db.query(Module).filter(Module.course_id == course.id).order_by(Module.order_index).all()
    resp.modules = []
    for mod in modules:
        mb = ModuleBrief.model_validate(mod)
        mb.lesson_count = db.query(Lesson).filter(Lesson.module_id == mod.id).count()
        resp.modules.append(mb)
    return resp


@router.get("/{course_slug}/modules/{module_slug}", response_model=ModuleResponse)
def get_module(course_slug: str, module_slug: str, db: Session = Depends(get_db)):
    """Get a module with its lessons."""
    course = db.query(Course).filter(Course.slug == course_slug).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    module = db.query(Module).filter(Module.course_id == course.id, Module.slug == module_slug).first()
    if not module:
        raise HTTPException(status_code=404, detail="Module not found")

    resp = ModuleResponse.model_validate(module)
    lessons = db.query(Lesson).filter(Lesson.module_id == module.id).order_by(Lesson.order_index).all()
    resp.lessons = [LessonBrief.model_validate(l) for l in lessons]
    return resp


@router.get("/{course_slug}/modules/{module_slug}/lessons/{lesson_slug}", response_model=LessonResponse)
def get_lesson(course_slug: str, module_slug: str, lesson_slug: str, db: Session = Depends(get_db)):
    """Get a single lesson with full content."""
    course = db.query(Course).filter(Course.slug == course_slug).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    module = db.query(Module).filter(Module.course_id == course.id, Module.slug == module_slug).first()
    if not module:
        raise HTTPException(status_code=404, detail="Module not found")

    lesson = db.query(Lesson).filter(Lesson.module_id == module.id, Lesson.slug == lesson_slug).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")

    return LessonResponse.model_validate(lesson)
