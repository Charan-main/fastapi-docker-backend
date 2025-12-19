from app.schemas import EmployeeCreate, EmployeeResponse
from fastapi import APIRouter, HTTPException, status
from app.crud import create_employee, get_employees

router = APIRouter(prefix="/employees", tags=["Employees"])

@router.post('/', response_model=dict)
def create_employees(employee:EmployeeCreate):
    try:
        create_employee(employee)
        return {"Message":"Employee Created Successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    
@router.get('/',response_model=list[EmployeeResponse])
def get_employes():
    return get_employees()
