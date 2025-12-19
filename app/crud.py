from app.schemas import EmployeeCreate
from app.database import get_connection

def create_employee(employee:EmployeeCreate):
    con = get_connection()
    cursor = con.cursor()
    query = """
        INSERT INTO employees(name, email, role, salary)
            VALUES(%s, %s, %s, %s)
        """
    cursor.execute(query, (employee.name, employee.email,employee.role,employee.salary))
    con.commit()
    cursor.close()
    con.close()

def get_employees():
    con = get_connection()
    cursor = con.cursor(dictionary=True)
    cursor.execute("SELECT * FROM employees")
    employee = cursor.fetchall()
    cursor.close()
    con.close()
    return employee
