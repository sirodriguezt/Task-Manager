from fastapi import APIRouter, HTTPException, Depends
from app.schemas.project_schemas import CreateProjectRequest, ProjectResponse
from app.repositories.company_repository import CompanyRepository
from app.repositories.project_repository import ProjectRepository
from app.services.project_service import ProjectService
from sqlmodel import Session
from app.db.session import get_session
from typing import List

router = APIRouter(prefix="/companies/{company_id}/projects", tags=["projects"])

@router.get('/', response_model=List[ProjectResponse])
def list_projects(company_id: str,
                  session:Session = Depends(get_session)):
    try:
        company_repository = CompanyRepository(session)
        project_repository = ProjectRepository(session)
        project_service = ProjectService(company_repository=company_repository,
                                         project_repository=project_repository)
        return project_service.list_projects(company_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post('/', response_model=ProjectResponse)
def create_project(company_id: str, 
                   request:CreateProjectRequest,
                   session : Session = Depends(get_session)):
    try:
        company_repository = CompanyRepository(session)
        project_repository = ProjectRepository(session)
        project_service = ProjectService(company_repository=company_repository,
                                         project_repository=project_repository)
        return project_service.create_project(name= request.name, 
                                                description=request.description, 
                                                company_id=company_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))