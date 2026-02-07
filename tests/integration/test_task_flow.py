from app.repositories.employee_repository import EmployeeRepository
from app.repositories.company_repository import CompanyRepository
from app.repositories.project_repository import ProjectRepository
from app.repositories.task_repository import TaskRepository
from app.services.employee_service import EmployeeService
from app.services.project_service import ProjectService
from app.services.task_service import TaskService
from datetime import datetime
import pytest

def test_task_full_flow(): #chatgpt
    # 1. Crear repositorios reales
    company_repository = CompanyRepository()
    employee_repository = EmployeeRepository()
    project_repository = ProjectRepository()
    task_repository = TaskRepository()

    # 2. Crear servicios reales
    employee_service = EmployeeService(
        employee_repository=employee_repository,
        company_repository=company_repository
    )

    project_service = ProjectService(
        project_repository=project_repository,
        company_repository=company_repository
    )

    task_service = TaskService(
        task_repository=task_repository,
        employee_repository=employee_repository,
        company_repository=company_repository,
        project_repository=project_repository
    )

    # 3. Crear company
    company = company_repository.create({
        "company_id": "company-1",
        "name": "ACME",
        "normalized_name": "acme",
        "creation_date": datetime.now()
    })

    # 4. Crear employee usando service
    employee = employee_service.create_employee(
        name="Alice",
        dni=1,
        company_id=company["company_id"]
    )

    # 5. Crear project
    project = project_repository.create({
        "project_id": "project-1",
        "name": "Project A",
        "company_id": company["company_id"],
        "description" : "integration test"
    })

    # 6. Crear task
    task = task_repository.create({
        "task_id": "task-1",
        "name": "Test Task",
        "description": "Integration test",
        "status": "pending",
        "company_id": company["company_id"],
        "project_id": project["project_id"],
        "employee_id": None
    })

    # 7. Asignar task
    assigned_task = task_service.assign_task(
        task_id=task["task_id"],
        employee_id=employee["id"]
    )

    assert assigned_task["status"] == "in_progress"

    # 8. Completar task
    completed_task = task_service.complete_task(
        task_id=task["task_id"],
        employee_id=employee["id"]
    )

    assert completed_task["status"] == "done"
    assert "completion_date" in completed_task

def test_employee_cannot_complete_task_assigned_to_other_employee():
    company_repository = CompanyRepository()
    employee_repository = EmployeeRepository()
    project_repository = ProjectRepository()
    task_repository = TaskRepository()

    employee_service = EmployeeService(
        employee_repository=employee_repository,
        company_repository=company_repository
    )

    project_service = ProjectService(
        project_repository=project_repository,
        company_repository=company_repository
    )

    task_service = TaskService(
        task_repository=task_repository,
        employee_repository=employee_repository,
        company_repository=company_repository,
        project_repository=project_repository
    )

    company = company_repository.create({
        "name": "ACME",
        "normalized_name": "acme",
        "creation_date": datetime.now()
    })

    employeeA = employee_service.create_employee(
        name="Alice",
        dni=1,
        company_id=company["company_id"]
    )
    employeeB = employee_service.create_employee(
        name="Alicia",
        dni=2,
        company_id=company["company_id"]
    )

    project = project_service.create_project(
        name= "Project A",
        description="integration test",
        company_id= company["company_id"]
    )

    task = task_service.create_task(
        name= "Test Task",
        description= "Integration test",
        company_id= company["company_id"],
        project_id= project["project_id"],
    )

    assigned_task = task_service.assign_task(
        task_id=task["task_id"],
        employee_id=employeeA["id"]
    )

    assert assigned_task["status"] == "in_progress"

    with pytest.raises(ValueError) as exc:
        task_service.complete_task(
            task_id=task["task_id"],
            employee_id=employeeB["id"]
            )
    assert str(exc.value) == "Task is not assigned to this employee"