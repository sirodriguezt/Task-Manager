from app.repositories.company_repository import CompanyRepository
from app.repositories.employee_repository import EmployeeRepository
from app.models.employee_model import Employee

class EmployeeService:
    def __init__(self, employee_repository:EmployeeRepository, company_repository:CompanyRepository):
        self.employee_repository = employee_repository
        self.company_repository = company_repository
    
    def create_employee(self, name:str, dni:int, company_id: str):
        if self.company_repository.get_by_id(company_id) is None:
            raise ValueError("Company not Found") 
        
        if not name or not name.strip():
            raise ValueError("Employee name cannot be empty")
        
        if dni is None:
            raise ValueError("Employee dni cannot be empty")
        
        if self.employee_repository.dni_exists(dni):
            raise ValueError("Employee dni is already registered")
        
        employee = Employee(
            name = name.strip(),
            dni = dni,
            company_id=company_id
        )
        return self.employee_repository.create(employee)
    
    def list_employees(self, company_id:str):
        if self.company_repository.get_by_id(company_id) is None:
            raise ValueError("Company not Found")
        
        return self.employee_repository.list_by_company(company_id)
        
    def update_employee_status(self, company_id, employee_id, status):
        
        if status not in ("active", "inactive"):
            raise ValueError("Invalid employee status")
    
        employee = self.employee_repository.get_by_id(employee_id)

        if employee is None:
            raise ValueError("Employee not found")
        
        if employee.company_id != company_id:
            raise ValueError("Employee does not belong to this company")
        employee.status = status
        return self.employee_repository.update(employee)