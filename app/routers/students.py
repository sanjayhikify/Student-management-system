from fastapi import APIRouter, Query
from app.schemas.students import StudentCreate,StudentResponse
router = APIRouter(prefix="/students")

@router.post("/",response_model= StudentResponse)
def create_student(student: StudentCreate):
    return {
        "id":1,
        "name":student.name,
        "email":student.email,
        "age":student.age,
        "department":student.department,
        "password": "secret123"
    }
