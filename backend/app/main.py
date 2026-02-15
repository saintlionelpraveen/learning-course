"""FastAPI application entrypoint — mounts all routers and serves frontend."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

from .database import engine, Base
from .models import *  # noqa: F401,F403 — ensure models are registered
from .routers import auth, courses, quizzes, progress, playground, admin

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="LearnCode — Interactive Programming Platform",
    description="Learn HTML, CSS, JavaScript, Python, and DSA with animated lessons, quizzes, and gamification.",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount API routers
app.include_router(auth.router)
app.include_router(courses.router)
app.include_router(quizzes.router)
app.include_router(progress.router)
app.include_router(playground.router)
app.include_router(admin.router)

# Serve frontend static files
FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "frontend")
if os.path.exists(FRONTEND_DIR):
    app.mount("/css", StaticFiles(directory=os.path.join(FRONTEND_DIR, "css")), name="css")
    app.mount("/js", StaticFiles(directory=os.path.join(FRONTEND_DIR, "js")), name="js")
    app.mount("/assets", StaticFiles(directory=os.path.join(FRONTEND_DIR, "assets")), name="assets")


# Frontend page routes
def _serve_page(page: str):
    path = os.path.join(FRONTEND_DIR, page)
    if os.path.exists(path):
        return FileResponse(path)
    return FileResponse(os.path.join(FRONTEND_DIR, "index.html"))


@app.get("/")
def serve_index():
    return _serve_page("index.html")


@app.get("/login")
def serve_login():
    return _serve_page("login.html")


@app.get("/register")
def serve_register():
    return _serve_page("register.html")


@app.get("/dashboard")
def serve_dashboard():
    return _serve_page("dashboard.html")


@app.get("/course/{slug}")
def serve_course(slug: str):
    return _serve_page("course.html")


@app.get("/lesson/{course}/{module}/{lesson}")
def serve_lesson(course: str, module: str, lesson: str):
    return _serve_page("lesson.html")


@app.get("/playground")
def serve_playground():
    return _serve_page("playground.html")


@app.get("/quiz/{lesson_id}")
def serve_quiz(lesson_id: int):
    return _serve_page("quiz.html")


@app.get("/leaderboard")
def serve_leaderboard():
    return _serve_page("leaderboard.html")


@app.get("/admin-panel")
def serve_admin():
    return _serve_page("admin.html")


@app.on_event("startup")
async def startup_event():
    """Seed database on first run."""
    from .seed_data import seed_all
    from .database import SessionLocal
    db = SessionLocal()
    try:
        from .models.course import Course
        if db.query(Course).count() == 0:
            seed_all(db)
            print("✅ Database seeded successfully!")
        else:
            print("📦 Database already contains data, skipping seed.")
    finally:
        db.close()
