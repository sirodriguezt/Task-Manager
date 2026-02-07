from fastapi import APIRouter, HTTPException, Depends
from app.schemas.task_schemas import CreateTaskRequest, TaskResponse, AssignTaskRequest, CompleteTaskRequest
from app.services.task_service import TaskService
from app.repositories.company_repository import CompanyRepository
from app.repositories.employee_repository import EmployeeRepository
from app.repositories.project_repository import ProjectRepository
from app.repositories.task_repository import TaskRepository
from sqlmodel import Session
from app.db.session import get_session
from datetime import datetime

router = APIRouter(
    prefix="/companies/{company_id}/projects/{project_id}/tasks",
    tags=["tasks"]
)

task_actions_router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("/", response_model=list[TaskResponse])
def list_tasks(company_id: str,
               project_id: str,
               session:Session = Depends(get_session)):
    try:
        company_repository = CompanyRepository(session)
        employee_repository = EmployeeRepository(session)
        project_repository = ProjectRepository(session)
        task_repository = TaskRepository(session)
        task_service = TaskService(
            company_repository=company_repository,
            employee_repository=employee_repository,
            project_repository=project_repository,
            task_repository=task_repository)
        return task_service.list_tasks(company_id, project_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/", response_model=TaskResponse)
def create_task(
    company_id: str,
    project_id: str,
    request: CreateTaskRequest,
    session:Session = Depends(get_session)
):
    try:
        company_repository = CompanyRepository(session)
        employee_repository = EmployeeRepository(session)
        project_repository = ProjectRepository(session)
        task_repository = TaskRepository(session)
        task_service = TaskService(
            company_repository=company_repository,
            employee_repository=employee_repository,
            project_repository=project_repository,
            task_repository=task_repository)
        return task_service.create_task(
            name=request.name,
            description=request.description,
            company_id=company_id,
            project_id=project_id
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
@task_actions_router.patch("/{task_id}/assign", response_model=TaskResponse) 
def assign_task(task_id: str, request: AssignTaskRequest, session:Session = Depends(get_session)):
    try:
        company_repository = CompanyRepository(session)
        employee_repository = EmployeeRepository(session)
        project_repository = ProjectRepository(session)
        task_repository = TaskRepository(session)
        task_service = TaskService(
            company_repository=company_repository,
            employee_repository=employee_repository,
            project_repository=project_repository,
            task_repository=task_repository)
        return task_service.assign_task(
            task_id = task_id,
            employee_id = request.employee_id
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
@task_actions_router.patch("/{task_id}/complete", response_model=TaskResponse)
def complete_task(task_id:str, request: CompleteTaskRequest, session:Session = Depends(get_session)):
    try:
        company_repository = CompanyRepository(session)
        employee_repository = EmployeeRepository(session)
        project_repository = ProjectRepository(session)
        task_repository = TaskRepository(session)
        task_service = TaskService(
            company_repository=company_repository,
            employee_repository=employee_repository,
            project_repository=project_repository,
            task_repository=task_repository)
        return task_service.complete_task(
            task_id = task_id,
            employee_id = request.employee_id
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))