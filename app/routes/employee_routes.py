from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session
from app.db.session import get_session
from typing import List

from app.schemas.employee_schemas import CreateEmployeeRequest, EmployeeResponse, UpdateEmployeeStatusRequest
from app.repositories.company_repository import CompanyRepository
from app.repositories.employee_repository import EmployeeRepository
from app.services.employee_service import EmployeeService

router = APIRouter(prefix="/company/{company_id}/employees" , tags=["employees"])


@router.post("/", response_model=EmployeeResponse)
def create_employee(company_id: str, 
                    request: CreateEmployeeRequest,
                    session:Session=Depends(get_session)):
    try:
        company_repository = CompanyRepository(session)
        employee_repository = EmployeeRepository(session)
        employee_service = EmployeeService(
            employee_repository=employee_repository,
            company_repository=company_repository)
        return employee_service.create_employee(name= request.name, 
                                                dni=request.dni, 
                                                company_id=company_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
@router.get("/", response_model=List[EmployeeResponse]) 
def list_employees(company_id: str, session:Session=Depends(get_session)):
    try:
        company_repository = CompanyRepository(session)
        employee_repository = EmployeeRepository(session)
        employee_service = EmployeeService(
            employee_repository=employee_repository,
            company_repository=company_repository)
        return employee_service.list_employees(company_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    
@router.patch("/{employee_id}", response_model=EmployeeResponse)
def update_employee_status(
    company_id: str,
    employee_id: str,
    request: UpdateEmployeeStatusRequest,
    session:Session=Depends(get_session)
):
    try:
        company_repository = CompanyRepository(session)
        employee_repository = EmployeeRepository(session)
        employee_service = EmployeeService(
            employee_repository=employee_repository,
            company_repository=company_repository)
        return employee_service.update_employee_status(
            company_id=company_id,
            employee_id=employee_id,
            status=request.status
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
