"""Models package - import all models for SQLAlchemy to discover them."""
from .user import User
from .course import Course, Module, Lesson
from .quiz import Quiz, QuizQuestion, QuizResult
from .progress import UserProgress, Achievement, UserAchievement, DailyStreak

__all__ = [
    "User", "Course", "Module", "Lesson",
    "Quiz", "QuizQuestion", "QuizResult",
    "UserProgress", "Achievement", "UserAchievement", "DailyStreak",
]
