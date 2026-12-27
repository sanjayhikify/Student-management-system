from fastapi import APIRouter

router = APIRouter(prefix="/courses")

@router.get("/")
def get_courses():
    return {"message" : "All courses"}

@router.get("/{course_name}")
def get_course_name(course_name: str):
    return {"course name: " : course_name}
