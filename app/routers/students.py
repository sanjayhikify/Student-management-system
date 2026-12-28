from fastapi import APIRouter, Query

router = APIRouter(prefix="/students")

@router.get("/")
def get_students(year:int, department: str=Query(min_length=3),limit: int=Query(default=10,ge=1,le=100)):
    return {
        "department": department,
        "year": year,
        "limit": limit
    }