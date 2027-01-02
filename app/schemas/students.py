from pydantic import BaseModel, ConfigDict, Field, EmailStr

class StudentCreate(BaseModel):
    name: str = Field(min_length=3,max_length=50)
    email: EmailStr
    age: int = Field(ge=16,le=100)
    department: str


class StudentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id:int
    name:str
    email:str
    age:int
    department:str