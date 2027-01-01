from sqlalchemy.orm import Session
from app.database import get_db
from app.models.student import Student
from app.schemas.students import StudentCreate,StudentResponse
from fastapi import APIRouter, Depends, HTTPException

router = APIRouter(prefix="/students")

@router.post("/")
def create_student(student: StudentCreate,
                   db: Session = Depends(get_db)):
    new_student = Student(
        name=student.name,
        email=student.email,
        age=student.age,
        department=student.department
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "message": "Student created successfully",
        "student": {
            "id": new_student.id,
            "name": new_student.name,
            "email": new_student.email,
            "age": new_student.age,
            "department": new_student.department
        }
    }

@router.get("/",response_model=list[StudentResponse])
def get_students(db: Session=Depends(get_db)):
    students = db.query(Student).all()
    return students

@router.get("/{student_id}",response_model=StudentResponse)
def get_student(student_id: int,db: Session=Depends(get_db)):

    student = db.query(Student).filter(Student.id==student_id).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return student