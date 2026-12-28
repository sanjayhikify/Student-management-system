from fastapi import APIRouter, Query
from app.schemas.students import StudentCreate
router = APIRouter(prefix="/students")

@router.post("/")
def create_student(student: StudentCreate):
    return {
        "message": "Student created successfully",
        "student": student
    }
