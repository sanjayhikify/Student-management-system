# python -m uvicorn app.main:app --reload
# http://127.0.0.1:8000
from fastapi import FastAPI
from app.routers import students,courses

app = FastAPI()
app.include_router(students.router)
app.include_router(courses.router)

@app.get("/")
def home():
    return {"message" : "student management system"}
