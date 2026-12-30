from sqlalchemy import String,Integer
from sqlalchemy.orm import Mapped,mapped_column
from app.models.base import Base

class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    name: Mapped[str] = mapped_column(String(50))
    email: Mapped[str] = mapped_column(String(100),unique=True)
    age: Mapped[int] = mapped_column(Integer)
    department: Mapped[str] = mapped_column(String(50))
