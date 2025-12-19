from app.models import create_employee_table
from fastapi import FastAPI
from app.routes.employees import router as employee_route
 
app = FastAPI(title="Employee Management API")

@app.on_event('startup')
def startup_event():
    create_employee_table()

app.include_router(employee_route)

@app.get('/')
def root():
    return {"Message":"Employee Management API is running"}
 
