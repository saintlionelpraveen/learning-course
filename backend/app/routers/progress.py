"""Progress tracking and achievements API routes."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func as sqlfunc
from datetime import datetime, date
from ..database import get_db
from ..models.user import User
from ..models.course import Course, Module, Lesson
from ..models.quiz import QuizResult
from ..models.progress import UserProgress, Achievement, UserAchievement, DailyStreak
from ..schemas.progress import ProgressUpdate, ProgressResponse, AchievementResponse, LeaderboardEntry, DashboardStats
from ..services.auth_service import get_current_user
from typing import List

router = APIRouter(prefix="/api/progress", tags=["Progress"])


@router.post("/complete")
def complete_lesson(data: ProgressUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Mark a lesson as completed and award XP."""
    lesson = db.query(Lesson).filter(Lesson.id == data.lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")

    # Check if already completed
    progress = db.query(UserProgress).filter(
        UserProgress.user_id == current_user.id,
        UserProgress.lesson_id == data.lesson_id,
    ).first()

    if progress and progress.completed:
        return {"message": "Lesson already completed", "xp_earned": 0}

    if not progress:
        progress = UserProgress(
            user_id=current_user.id,
            lesson_id=data.lesson_id,
        )
        db.add(progress)

    progress.completed = 1
    progress.completed_at = datetime.utcnow()
    if data.code_saved:
        progress.code_saved = data.code_saved

    # Award XP
    current_user.xp_points += lesson.xp_reward
    current_user.level = (current_user.xp_points // 100) + 1

    # Update daily streak
    today = date.today()
    today_streak = db.query(DailyStreak).filter(
        DailyStreak.user_id == current_user.id,
        sqlfunc.date(DailyStreak.streak_date) == today,
    ).first()
    if not today_streak:
        db.add(DailyStreak(user_id=current_user.id))
        # Count consecutive days
        streaks = db.query(DailyStreak).filter(DailyStreak.user_id == current_user.id).order_by(DailyStreak.streak_date.desc()).all()
        current_user.streak_days = len(streaks)

    # Check achievements
    _check_achievements(db, current_user)

    db.commit()
    return {"message": "Lesson completed!", "xp_earned": lesson.xp_reward}


@router.get("/dashboard", response_model=DashboardStats)
def get_dashboard(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Get dashboard statistics for current user."""
    total_courses = db.query(Course).count()
    total_lessons = db.query(Lesson).count()
    completed_lessons = db.query(UserProgress).filter(
        UserProgress.user_id == current_user.id,
        UserProgress.completed == 1,
    ).count()
    quizzes_passed = db.query(QuizResult).filter(
        QuizResult.user_id == current_user.id,
        QuizResult.passed == 1,
    ).count()

    # Recent achievements
    user_achievements = (
        db.query(Achievement, UserAchievement)
        .join(UserAchievement, Achievement.id == UserAchievement.achievement_id)
        .filter(UserAchievement.user_id == current_user.id)
        .order_by(UserAchievement.earned_at.desc())
        .limit(5)
        .all()
    )
    recent = [
        AchievementResponse(
            id=a.id, title=a.title, description=a.description,
            icon=a.icon, xp_reward=a.xp_reward, earned=True,
            earned_at=ua.earned_at,
        )
        for a, ua in user_achievements
    ]

    return DashboardStats(
        total_courses=total_courses,
        completed_lessons=completed_lessons,
        total_lessons=total_lessons,
        quizzes_passed=quizzes_passed,
        total_xp=current_user.xp_points,
        level=current_user.level,
        streak_days=current_user.streak_days,
        recent_achievements=recent,
    )


@router.get("/achievements", response_model=List[AchievementResponse])
def get_achievements(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Get all achievements with earned status for current user."""
    achievements = db.query(Achievement).all()
    earned_ids = {
        ua.achievement_id
        for ua in db.query(UserAchievement).filter(UserAchievement.user_id == current_user.id).all()
    }
    result = []
    for a in achievements:
        result.append(AchievementResponse(
            id=a.id, title=a.title, description=a.description,
            icon=a.icon, xp_reward=a.xp_reward,
            earned=a.id in earned_ids,
        ))
    return result


@router.get("/leaderboard", response_model=List[LeaderboardEntry])
def get_leaderboard(db: Session = Depends(get_db)):
    """Get top 50 users by XP."""
    users = db.query(User).filter(User.is_active == True).order_by(User.xp_points.desc()).limit(50).all()
    return [
        LeaderboardEntry(
            rank=i + 1,
            username=u.username,
            full_name=u.full_name,
            xp_points=u.xp_points,
            level=u.level,
            streak_days=u.streak_days,
        )
        for i, u in enumerate(users)
    ]


def _check_achievements(db: Session, user: User):
    """Check and award any new achievements."""
    completed = db.query(UserProgress).filter(
        UserProgress.user_id == user.id, UserProgress.completed == 1
    ).count()

    achievements = db.query(Achievement).all()
    earned = {
        ua.achievement_id
        for ua in db.query(UserAchievement).filter(UserAchievement.user_id == user.id).all()
    }

    for a in achievements:
        if a.id in earned:
            continue
        awarded = False
        if a.requirement_type == "lessons_completed" and completed >= a.requirement_value:
            awarded = True
        elif a.requirement_type == "xp" and user.xp_points >= a.requirement_value:
            awarded = True
        elif a.requirement_type == "streak" and user.streak_days >= a.requirement_value:
            awarded = True

        if awarded:
            db.add(UserAchievement(user_id=user.id, achievement_id=a.id))
            user.xp_points += a.xp_reward
