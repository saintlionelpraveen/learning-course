"""Database seeder — populates courses, modules, lessons, quizzes, achievements."""
from sqlalchemy.orm import Session
from .models.user import User
from .models.course import Course, Module, Lesson
from .models.progress import Achievement
from .services.auth_service import hash_password
from .config import ADMIN_EMAIL, ADMIN_PASSWORD

# Import per-course seeders
from .seeds.html_seed import seed_html
from .seeds.css_seed import seed_css
from .seeds.js_seed import seed_javascript
from .seeds.python_seed import seed_python
from .seeds.dsa_seed import seed_dsa
from .seeds.mysql_seed import seed_mysql


def seed_all(db: Session):
    _seed_admin(db)
    _seed_achievements(db)

    # Seed all 6 courses
    seed_html(db)
    seed_css(db)
    seed_javascript(db)
    seed_python(db)
    seed_dsa(db)
    seed_mysql(db)

    db.commit()

    # Update total_lessons counts
    for c in db.query(Course).all():
        c.total_lessons = sum(
            db.query(Lesson).filter(Lesson.module_id == m.id).count()
            for m in db.query(Module).filter(Module.course_id == c.id).all()
        )
    db.commit()


def _seed_admin(db):
    admin = User(username="admin", email=ADMIN_EMAIL,
                 hashed_password=hash_password(ADMIN_PASSWORD),
                 full_name="Admin User", is_admin=True, xp_points=0)
    db.add(admin)
    db.flush()


def _seed_achievements(db):
    achs = [
        ("First Steps", "Complete your first lesson", "🎯", 25, "lessons_completed", 1),
        ("Getting Started", "Complete 5 lessons", "⭐", 50, "lessons_completed", 5),
        ("Quick Learner", "Complete 10 lessons", "🚀", 100, "lessons_completed", 10),
        ("Dedicated", "Complete 25 lessons", "💪", 200, "lessons_completed", 25),
        ("Scholar", "Complete 50 lessons", "📚", 300, "lessons_completed", 50),
        ("Master Coder", "Complete 75 lessons", "👑", 500, "lessons_completed", 75),
        ("Legend", "Complete 100 lessons", "🏅", 1000, "lessons_completed", 100),
        ("XP Hunter", "Earn 500 XP", "💎", 50, "xp", 500),
        ("XP Champion", "Earn 1000 XP", "🏆", 100, "xp", 1000),
        ("XP Legend", "Earn 2000 XP", "👑", 200, "xp", 2000),
        ("XP Titan", "Earn 5000 XP", "🌟", 500, "xp", 5000),
        ("Streak Starter", "3 day streak", "🔥", 30, "streak", 3),
        ("On Fire", "7 day streak", "🔥", 100, "streak", 7),
        ("Two Weeks Strong", "14 day streak", "💪", 200, "streak", 14),
        ("Unstoppable", "30 day streak", "💥", 500, "streak", 30),
        ("Quiz Whiz", "Pass 10 quizzes", "🧠", 100, "quizzes_passed", 10),
        ("Quiz Master", "Pass 25 quizzes", "🎓", 250, "quizzes_passed", 25),
        ("Course Completer", "Finish a course", "🎯", 200, "courses_completed", 1),
        ("Triple Threat", "Finish 3 courses", "⚡", 500, "courses_completed", 3),
        ("Full Stack", "Finish all 6 courses", "🌈", 1500, "courses_completed", 6),
    ]
    for title, desc, icon, xp, rtype, rval in achs:
        db.add(Achievement(title=title, description=desc, icon=icon,
                           xp_reward=xp, requirement_type=rtype, requirement_value=rval))
    db.flush()
