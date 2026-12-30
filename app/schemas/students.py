from pydantic import BaseModel,Field, EmailStr

class StudentCreate(BaseModel):
    name: str = Field(min_length=3,max_length=50)
    email: EmailStr
    age: int = Field(ge=16,le=100)
    department: str


class StudentResponse(BaseModel):
    id:int
    name:str
    email:str
    age:int
    department:str