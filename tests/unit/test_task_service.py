from app.services.task_service import TaskService
from app.repositories.task_repository import TaskRepository
from app.repositories.employee_repository import EmployeeRepository
from app.repositories.company_repository import CompanyRepository
from app.repositories.project_repository import ProjectRepository
from datetime import datetime
import pytest


def test_assign_task_success():
    task_repository = TaskRepository() # Cada test debe ser autocontenido 
    employee_repository = EmployeeRepository()
    company_repository = CompanyRepository()
    project_repository = ProjectRepository()

    task_service = TaskService(
        task_repository=task_repository,
        employee_repository=employee_repository,
        company_repository = company_repository,
        project_repository = project_repository
    )
    
    task = {
        "task_id": "task-1",
        "name": "Test task",
        "description": "Testing assignment",
        "status": "pending",
        "company_id": "company-1",
        "project_id": "project-1",
        "employee_id": None
        }

    task_repository._tasks.append(task)
    
    employee = {
        "id": "employee-1",
        "name": "Alice",
        "status": "active",
        "company_id": "company-1"
        }

    employee_repository.employees.append(employee)

    result = task_service.assign_task(
        task_id="task-1",
        employee_id="employee-1"
        )
    
    assert result["status"] == "in_progress"
    assert result["employee_id"] == "employee-1"
    assert task_repository._tasks[0]["status"] == "in_progress"

def test_task_not_pending():
    task_repository = TaskRepository()
    employee_repository = EmployeeRepository()
    company_repository = CompanyRepository()
    project_repository = ProjectRepository()

    task_service = TaskService(
        task_repository=task_repository,
        employee_repository=employee_repository,
        company_repository = company_repository,
        project_repository = project_repository
    )

    task = {
        "task_id": "task-1",
        "name": "Test task",
        "description": "Testing assignment",
        "status": "done",
        "company_id": "company-1",
        "project_id": "project-1",
        "employee_id": None
        }
    task_repository._tasks.append(task)
    
    employee = {
        "id": "employee-1",
        "name": "Alice",
        "status": "active",
        "company_id": "company-1"
        }

    employee_repository.employees.append(employee)

    with pytest.raises(ValueError) as exc:
        task_service.assign_task(
            task_id="task-1",
            employee_id="employee-1"
        )

    assert str(exc.value) == "Task status must be pending to be assigned"

def test_employee_not_exist():
    task_repository = TaskRepository()
    employee_repository = EmployeeRepository()
    company_repository = CompanyRepository()
    project_repository = ProjectRepository()

    task_service = TaskService(
        task_repository=task_repository,
        employee_repository=employee_repository,
        company_repository=company_repository,
        project_repository=project_repository
    )

    company_repository._companies.append({
        "company_id": "company-1",
        "name": "ACME",
        "normalized_name": "acme",
        "creation_date": datetime.now()
    })

    task_repository._tasks.append({
        "task_id": "task-1",
        "name": "Test task",
        "description": "Testing assignment",
        "status": "pending",
        "company_id": "company-1",
        "project_id": "project-1",
        "employee_id": None
    })

    with pytest.raises(ValueError) as exc:
        task_service.assign_task(
            task_id="task-1",
            employee_id="employee-1"
        )

    assert str(exc.value) == "Employee not Found"

def test_inactive_employee():
    task_repository = TaskRepository()
    employee_repository = EmployeeRepository()
    company_repository = CompanyRepository()
    project_repository = ProjectRepository()

    task_service = TaskService(
        task_repository= task_repository,
        employee_repository=employee_repository,
        company_repository=company_repository,
        project_repository=project_repository
    )
    
    company_repository._companies.append({
        "company_id": "company-1",
        "name": "ACME",
        "normalized_name": "acme",
        "creation_date": datetime.now()
    })

    task_repository._tasks.append({
        "task_id": "task-1",
        "name": "Test task",
        "description": "Testing assignment",
        "status": "pending",
        "company_id": "company-1",
        "project_id": "project-1",
        "employee_id": None
    })

    employee_repository.employees.append({
        "id": "employee-1",
        "name": "Alice",
        "status": "inactive",
        "company_id": "company-1"
    })

    with pytest.raises(ValueError) as exc:
        task_service.assign_task(
            task_id="task-1",
            employee_id="employee-1"
        )

    assert str(exc.value) == "Employee is not active"

def test_different_companies():
    task_repository = TaskRepository()
    employee_repository = EmployeeRepository()
    company_repository = CompanyRepository()
    project_repository = ProjectRepository()

    task_service = TaskService(
        task_repository= task_repository,
        employee_repository=employee_repository,
        company_repository=company_repository,
        project_repository=project_repository
    )
    
    company_repository._companies.append({
        "company_id": "company-1",
        "name": "ACME",
        "normalized_name": "acme",
        "creation_date": datetime.now()
    })
    company_repository._companies.append({
        "company_id": "company-2",
        "name": "ACME2",
        "normalized_name": "acme2",
        "creation_date": datetime.now()
    })

    task_repository._tasks.append({
        "task_id": "task-1",
        "name": "Test task",
        "description": "Testing assignment",
        "status": "pending",
        "company_id": "company-1",
        "project_id": "project-1",
        "employee_id": None
    })

    employee_repository.employees.append({
        "id": "employee-1",
        "name": "Alice",
        "status": "active",
        "company_id": "company-2"
    })

    with pytest.raises(ValueError) as exc:
        task_service.assign_task(
            task_id="task-1",
            employee_id="employee-1"
        )
    assert str(exc.value) == "Employee and task do not belong to same company"

def test_task_completion_success():
    task_repository = TaskRepository()
    employee_repository = EmployeeRepository()
    company_repository = CompanyRepository()
    project_repository = ProjectRepository()

    task_service = TaskService(
        task_repository= task_repository,
        employee_repository=employee_repository,
        company_repository=company_repository,
        project_repository=project_repository
    )
    task_repository._tasks.append({
        "task_id": "task-1",
        "name": "Test task",
        "description": "Testing completion",
        "status": "in_progress",
        "company_id": "company-1",
        "project_id": "project-1",
        "employee_id": "employee-1"
    })

    employee_repository.employees.append({
        "id": "employee-1",
        "name": "Alice",
        "status": "active",
        "company_id": "company-1"
    })
    result = task_service.complete_task(
        task_id="task-1",
        employee_id="employee-1"
    )
    assert result["status"] == "done"
    assert result["employee_id"] == "employee-1"
    saved_task = task_repository._tasks[0]
    assert saved_task["status"] == "done"
    assert saved_task["completion_date"] is not None

def test_task_not_exist():

    task_repository = TaskRepository()
    employee_repository = EmployeeRepository()
    company_repository = CompanyRepository()
    project_repository = ProjectRepository()

    task_service = TaskService(
        task_repository= task_repository,
        employee_repository=employee_repository,
        company_repository=company_repository,
        project_repository=project_repository
    )

    with pytest.raises(ValueError) as exc:
        task_service.complete_task(
            task_id="task-1",
            employee_id="employee-1"
        )
    assert str(exc.value) == "Task not Found"

def test_task_not_in_progress():
    task_repository = TaskRepository()
    employee_repository = EmployeeRepository()
    company_repository = CompanyRepository()
    project_repository = ProjectRepository()

    task_service = TaskService(
        task_repository=task_repository,
        employee_repository=employee_repository,
        company_repository = company_repository,
        project_repository = project_repository
    )

    task = {
        "task_id": "task-1",
        "name": "Test task",
        "description": "Testing assignment",
        "status": "pending",
        "company_id": "company-1",
        "project_id": "project-1",
        "employee_id": None
        }
    task_repository._tasks.append(task)
    
    employee = {
        "id": "employee-1",
        "name": "Alice",
        "status": "active",
        "company_id": "company-1"
        }

    employee_repository.employees.append(employee)

    with pytest.raises(ValueError) as exc:
        task_service.complete_task(
            task_id="task-1",
            employee_id="employee-1"
        )

    assert str(exc.value) == "Task status must be in progress to be completed"

def test_task_assigned_different_employee():
    task_repository = TaskRepository()
    employee_repository = EmployeeRepository()
    company_repository = CompanyRepository()
    project_repository = ProjectRepository()

    task_service = TaskService(
        task_repository=task_repository,
        employee_repository=employee_repository,
        company_repository = company_repository,
        project_repository = project_repository
    )
    task = {
        "task_id": "task-1",
        "name": "Test task",
        "description": "Testing assignment",
        "status": "in_progress",
        "company_id": "company-1",
        "project_id": "project-1",
        "employee_id": "employee-1"
        }
    task_repository._tasks.append(task)
    
    employee = {
        "id": "employee-2",
        "name": "Alice",
        "status": "active",
        "company_id": "company-1"
        }

    employee_repository.employees.append(employee)

    with pytest.raises(ValueError) as exc:
        task_service.complete_task(
            task_id="task-1",
            employee_id="employee-2"
        )

    assert str(exc.value) == "Task is not assigned to this employee"
    