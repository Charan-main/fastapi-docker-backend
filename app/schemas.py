from pydantic import BaseModel, EmailStr
from typing import Optional

class EmployeeCreate(BaseModel):
    name:str
    email:EmailStr
    role: Optional[str] = None
    salary:Optional[int] = None

class EmployeeResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    role: Optional[str]
    salary: Optional[int]
