from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session
from app.db.session import get_session
from typing import List
from app.repositories.company_repository import CompanyRepository
from app.services.company_service import CompanyService
from app.schemas.company_schemas import CreateCompanyRequest, CompanyResponse

router = APIRouter(prefix="/companies", tags=["companies"])

@router.post("/", response_model=CompanyResponse)
def create_company(
    request: CreateCompanyRequest,
    session: Session = Depends(get_session)
):
    try:
        repository = CompanyRepository(session)
        service = CompanyService(repository)
        return service.create_company(request.name)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[CompanyResponse])
def list_companies(
    session: Session = Depends(get_session)
):
    repository = CompanyRepository(session)
    service = CompanyService(repository)
    return service.list_companies()