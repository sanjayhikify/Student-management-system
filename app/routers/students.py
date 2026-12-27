from fastapi import APIRouter

router = APIRouter()

@router.get("/students")
def get_students():
    return {"message" : "All students"}

@router.get("/students/{student_id}")
def get_student(student_id: int):
    return {"student_id": student_id}