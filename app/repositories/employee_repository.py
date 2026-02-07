from sqlmodel import Session, select
from app.models.employee_model import Employee
from typing import Optional

class EmployeeRepository:
    def __init__(self, session:Session):
        self.session = session

    def dni_exists(self, dni:int) -> bool:
        statement = select(Employee).where(
            Employee.dni == dni
        )
        result = self.session.exec(statement).first()
        return result is not None 
    
    def create(self, employee: Employee) -> Employee:
        self.session.add(employee)
        self.session.commit()
        self.session.refresh(employee)
        return employee
    
    def update(self, employee: Employee) -> Employee:
        self.session.commit()
        self.session.refresh(employee)
        return employee
    
    def list_by_company(self, company_id:str) -> list[Employee]:
        statement = select(Employee).where(
            Employee.company_id == company_id
        )
        return self.session.exec(statement).all() 
    
    def get_by_id(self, employee_id:str) -> Optional[Employee]:
        statement = select(Employee).where(
            Employee.id == employee_id
        )
        return self.session.exec(statement).first()
    
    def get_by_dni(self, dni: int) -> Optional[Employee]:
        statement = select(Employee).where(Employee.dni == dni)
        return self.session.exec(statement).first()

    