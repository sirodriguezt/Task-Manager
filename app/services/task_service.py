from app.repositories.company_repository import CompanyRepository
from app.repositories.employee_repository import EmployeeRepository
from app.repositories.project_repository import ProjectRepository
from app.repositories.task_repository import TaskRepository
from app.models.task_model import Task
from datetime import datetime

class TaskService:
    def __init__(self, company_repository: CompanyRepository,
                  employee_repository:EmployeeRepository,
                  project_repository:ProjectRepository,
                  task_repository:TaskRepository):
        self.company_repository = company_repository
        self.employee_repository = employee_repository
        self.project_repository = project_repository
        self.task_repository = task_repository

    def create_task(self, company_id: int, project_id:int, name:str, description:str):
        if not self.company_repository.get_by_id(company_id):
            raise ValueError("Company not found")

        if not self.project_repository.project_belongs_to_company(
            project_id, company_id
        ):
            raise ValueError("Project not found in company")

        if not name or not name.strip():
            raise ValueError("Task name cannot be empty")
        
        task = Task(
            company_id=company_id,
            project_id=project_id,
            name=name.strip(),
            description=description
        )

        return self.task_repository.create(task)
    
    def list_tasks(self, company_id: str, project_id: str):
        if not self.company_repository.get_by_id(company_id):
            raise ValueError("Company not found")

        if not self.project_repository.project_belongs_to_company(
            project_id, company_id
        ):
            raise ValueError("Project not found in company")

        return self.task_repository.list_by_project(company_id, project_id)
    
    def assign_task(self, task_id:str, employee_id:str):
        task = self.task_repository.get_by_id(task_id)
        if not task:
            raise ValueError("Task not Found")
        
        if task.status != "pending":
            raise ValueError("Task status must be pending to be assigned")
        
        employee = self.employee_repository.get_by_id(employee_id)
        if not employee:
            raise ValueError("Employee not Found")
            
        if employee.status != "active":
            raise ValueError("Employee is not active")
        
        if employee.company_id != task.company_id:
            raise ValueError("Employee and task do not belong to same company")
        
        task.status = "in_progress"
        task.employee_id = employee_id
        
        return self.task_repository.update(task)
    
    def complete_task(self, task_id:str, employee_id:str):
        task = self.task_repository.get_by_id(task_id)
        if not task:
            raise ValueError("Task not Found")
        
        if task.status != "in_progress":
            raise ValueError("Task status must be in progress to be completed")
        
        if task.employee_id != employee_id:
            raise ValueError("Task is not assigned to this employee")
        
        task.status = "done"
        task.completion_date = datetime.now()
        return self.task_repository.update(task)
    

