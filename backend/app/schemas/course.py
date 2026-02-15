"""Pydantic schemas for course, module, and lesson responses."""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class LessonResponse(BaseModel):
    id: int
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

    class Config:
        from_attributes = True


class LessonBrief(BaseModel):
    id: int
    title: str
    slug: str
    difficulty: str = "beginner"
    xp_reward: int = 10
    order_index: int = 0
    completed: bool = False

    class Config:
        from_attributes = True


class ModuleResponse(BaseModel):
    id: int
    course_id: int
    title: str
    slug: str
    description: Optional[str] = None
    order_index: int = 0
    icon: str = "📖"
    lessons: List[LessonBrief] = []

    class Config:
        from_attributes = True


class ModuleBrief(BaseModel):
    id: int
    title: str
    slug: str
    description: Optional[str] = None
    order_index: int = 0
    icon: str = "📖"
    lesson_count: int = 0

    class Config:
        from_attributes = True


class CourseResponse(BaseModel):
    id: int
    title: str
    slug: str
    description: Optional[str] = None
    icon: str = "📘"
    color: str = "#6C63FF"
    difficulty: str = "Beginner"
    total_lessons: int = 0
    estimated_hours: int = 0
    modules: List[ModuleBrief] = []
    progress_percent: int = 0

    class Config:
        from_attributes = True


class CourseBrief(BaseModel):
    id: int
    title: str
    slug: str
    description: Optional[str] = None
    icon: str = "📘"
    color: str = "#6C63FF"
    difficulty: str = "Beginner"
    total_lessons: int = 0
    estimated_hours: int = 0
    progress_percent: int = 0

    class Config:
        from_attributes = True
