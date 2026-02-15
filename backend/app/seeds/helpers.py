"""Shared seed helpers."""
from ..models.course import Course, Module, Lesson
from ..models.quiz import Quiz, QuizQuestion


def add_lesson(db, mod_id, order, title, slug, content, code="", exercise="",
               hint="", solution="", anim="fade-in", diff="beginner", xp=10):
    lesson = Lesson(module_id=mod_id, order_index=order, title=title, slug=slug,
                    content=content, code_example=code, exercise=exercise,
                    exercise_hint=hint, exercise_solution=solution,
                    animation_type=anim, difficulty=diff, xp_reward=xp)
    db.add(lesson)
    db.flush()
    return db.query(Lesson).filter(Lesson.slug == slug, Lesson.module_id == mod_id).first()


def add_quiz(db, lesson_id, title, questions, xp=25):
    quiz = Quiz(lesson_id=lesson_id, title=title, xp_reward=xp)
    db.add(quiz)
    db.flush()
    for i, q in enumerate(questions):
        db.add(QuizQuestion(quiz_id=quiz.id, order_index=i,
                            question_text=q[0], option_a=q[1], option_b=q[2],
                            option_c=q[3], option_d=q[4], correct_option=q[5],
                            explanation=q[6] if len(q) > 6 else None))
    db.flush()


def add_module(db, course_id, title, slug, desc, order, icon="📖"):
    mod = Module(course_id=course_id, title=title, slug=slug,
                 description=desc, order_index=order, icon=icon)
    db.add(mod)
    db.flush()
    return mod
