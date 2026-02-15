"""Pydantic schemas for progress and achievements."""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class ProgressUpdate(BaseModel):
    lesson_id: int
    code_saved: Optional[str] = None


class ProgressResponse(BaseModel):
    total_lessons: int
    completed_lessons: int
    percentage: int
    xp_points: int
    level: int
    streak_days: int
    courses_progress: List[dict] = []

    class Config:
        from_attributes = True


class AchievementResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    icon: str = "🏆"
    xp_reward: int = 50
    earned: bool = False
    earned_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class LeaderboardEntry(BaseModel):
    rank: int
    username: str
    full_name: Optional[str] = None
    xp_points: int
    level: int
    streak_days: int

    class Config:
        from_attributes = True


class DashboardStats(BaseModel):
    total_courses: int = 0
    completed_lessons: int = 0
    total_lessons: int = 0
    quizzes_passed: int = 0
    total_xp: int = 0
    level: int = 1
    streak_days: int = 0
    recent_achievements: List[AchievementResponse] = []
