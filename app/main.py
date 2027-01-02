# python -m uvicorn app.main:app --reload
# http://127.0.0.1:8000
from fastapi import FastAPI
from app.database import engine
from app.models.base import Base
from app.models.student import Student
from app.routers import students,courses

app = FastAPI()
Base.metadata.create_all(bind=engine)

app.include_router(students.router)
app.include_router(courses.router)

@app.get("/")
def root():
    return {"message" : "student management system"}
