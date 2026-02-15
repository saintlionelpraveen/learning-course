"""SQLAlchemy ORM models for courses, modules, and lessons."""
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from ..database import Base


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    slug = Column(String(200), unique=True, index=True, nullable=False)
    description = Column(Text, nullable=True)
    icon = Column(String(50), default="📘")
    color = Column(String(20), default="#6C63FF")
    difficulty = Column(String(20), default="Beginner")
    total_lessons = Column(Integer, default=0)
    estimated_hours = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now())

    modules = relationship("Module", back_populates="course", cascade="all, delete-orphan")


class Module(Base):
    __tablename__ = "modules"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(200), nullable=False)
    slug = Column(String(200), index=True, nullable=False)
    description = Column(Text, nullable=True)
    order_index = Column(Integer, default=0)
    icon = Column(String(50), default="📖")
    created_at = Column(DateTime, server_default=func.now())

    course = relationship("Course", back_populates="modules")
    lessons = relationship("Lesson", back_populates="module", cascade="all, delete-orphan")


class Lesson(Base):
    __tablename__ = "lessons"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    module_id = Column(Integer, ForeignKey("modules.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(200), nullable=False)
    slug = Column(String(200), index=True, nullable=False)
    content = Column(Text, nullable=True)
    code_example = Column(Text, nullable=True)
    exercise = Column(Text, nullable=True)
    exercise_hint = Column(Text, nullable=True)
    exercise_solution = Column(Text, nullable=True)
    animation_type = Column(String(50), default="fade-in")
    difficulty = Column(String(20), default="beginner")
    xp_reward = Column(Integer, default=10)
    order_index = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now())

    module = relationship("Module", back_populates="lessons")
