from app.services.employee_service import EmployeeService
from app.repositories.employee_repository import EmployeeRepository
from app.repositories.company_repository import CompanyRepository
from datetime import datetime
import pytest

def test_create_employee_success():
    company_repository = CompanyRepository()
    employee_repository = EmployeeRepository()
    employee_service = EmployeeService(
        employee_repository=employee_repository,
        company_repository=company_repository
    )

    company_repository._companies.append({
        "company_id": "company-1",
        "name": "ACME",
        "normalized_name": "acme",
        "creation_date": datetime.now()
    })
    
    result = employee_service.create_employee(
        name= "Alice",
        dni=1,
        company_id="company-1"
    )
    assert result["name"] == "Alice"
    assert result["dni"] == 1
    assert result["status"] == "active"
    assert result["company_id"] == "company-1"
    assert employee_repository.employees[0] == result

def test_company_not_found():
    company_repository = CompanyRepository()
    employee_repository = EmployeeRepository()
    employee_service = EmployeeService(
        employee_repository=employee_repository,
        company_repository=company_repository
    )

    with pytest.raises(ValueError) as exc:
        employee_service.create_employee(
            name="Alice",
            dni=1,
            company_id="company-1"
        )
    assert str(exc.value) == "Company not Found"

def test_empty_employee_name():
    company_repository = CompanyRepository()
    employee_repository = EmployeeRepository()
    employee_service = EmployeeService(
        employee_repository=employee_repository,
        company_repository=company_repository
    )

    company_repository._companies.append({
        "company_id": "company-1",
        "name": "ACME",
        "normalized_name": "acme",
        "creation_date": datetime.now()
    })
    
    with pytest.raises(ValueError) as exc:
        employee_service.create_employee(
            name="",
            dni=1,
            company_id="company-1"
        )
    assert str(exc.value) == "Employee name cannot be empty"

def test_empty_employee_dni():
    company_repository = CompanyRepository()
    employee_repository = EmployeeRepository()
    employee_service = EmployeeService(
        employee_repository=employee_repository,
        company_repository=company_repository
    )

    company_repository._companies.append({
        "company_id": "company-1",
        "name": "ACME",
        "normalized_name": "acme",
        "creation_date": datetime.now()
    })
    
    with pytest.raises(ValueError) as exc:
        employee_service.create_employee(
            name="Alice",
            dni= None,
            company_id="company-1"
        )
    assert str(exc.value) == "Employee dni cannot be empty"

def test_existing_employee():
    company_repository = CompanyRepository()
    employee_repository = EmployeeRepository()
    employee_service = EmployeeService(
        employee_repository=employee_repository,
        company_repository=company_repository
    )

    company_repository._companies.append({
        "company_id": "company-1",
        "name": "ACME",
        "normalized_name": "acme",
        "creation_date": datetime.now()
    })
    employee_repository.employees.append({
        "name": "Alice",
        "dni":1,
        "id":"employee-1",
        "company_id":"company-1",
        "status":"active"
    })
    with pytest.raises(ValueError) as exc:
        employee_service.create_employee(
            name="Alice",
            dni=1,
            company_id="company-1"
        )
    assert str(exc.value) == "Employee dni is already registered"

def test_list_company_not_found():
    company_repository = CompanyRepository()
    employee_repository = EmployeeRepository()
    employee_service = EmployeeService(
        employee_repository=employee_repository,
        company_repository=company_repository
    )

    with pytest.raises(ValueError) as exc:
        employee_service.list_employees(
            company_id="company-1"
        )
    assert str(exc.value) == "Company not Found"

def test_list_employees_success():
    company_repository = CompanyRepository()
    employee_repository = EmployeeRepository()
    employee_service = EmployeeService(
        employee_repository=employee_repository,
        company_repository=company_repository
    )

    company_repository._companies.append({
        "company_id": "company-1",
        "name": "ACME",
        "normalized_name": "acme",
        "creation_date": datetime.now()
    })
    employee_repository.employees.append({
        "name": "Alice",
        "dni": 1,
        "id": "employee-1",
        "company_id": "company-1",
        "status": "active"
    })
    result = employee_service.list_employees(company_id="company-1")
    assert len(result) == 1
    assert result[0]["id"] == "employee-1"

def test_update_status_employee_not_found():
    company_repository = CompanyRepository()
    employee_repository = EmployeeRepository()
    employee_service = EmployeeService(
        employee_repository=employee_repository,
        company_repository=company_repository
    )
    company_repository._companies.append({
        "company_id": "company-1",
        "name": "ACME",
        "normalized_name": "acme",
        "creation_date": datetime.now()
    })
    with pytest.raises(ValueError) as exc:
        employee_service.update_employee_status(
            company_id="company-1",
            employee_id="employee-1",
            status="active"
        )
    assert str(exc.value) == "Employee not found"

def test_update_status_employee_different_company():
    company_repository = CompanyRepository()
    employee_repository = EmployeeRepository()
    employee_service = EmployeeService(
        employee_repository=employee_repository,
        company_repository=company_repository
    )
    company_repository._companies.append({
        "company_id": "company-1",
        "name": "ACME",
        "normalized_name": "acme",
        "creation_date": datetime.now()
    })
    employee_repository.employees.append({
        "name": "Alice",
        "dni":1,
        "id":"employee-1",
        "company_id":"company-2",
        "status":"active"
    })
    with pytest.raises(ValueError) as exc:
        employee_service.update_employee_status(
            company_id="company-1",
            employee_id="employee-1",
            status="active"
        )
    assert str(exc.value) == "Employee does not belong to this company"

def test_update_status_success():
    company_repository = CompanyRepository()
    employee_repository = EmployeeRepository()
    employee_service = EmployeeService(
        employee_repository=employee_repository,
        company_repository=company_repository
    )
    company_repository._companies.append({
        "company_id": "company-1",
        "name": "ACME",
        "normalized_name": "acme",
        "creation_date": datetime.now()
    })
    employee_repository.employees.append({
        "name": "Alice",
        "dni":1,
        "id":"employee-1",
        "company_id":"company-1",
        "status":"active"
    })
    result = employee_service.update_employee_status(
        company_id="company-1",
        employee_id="employee-1",
        status= "inactive"
    )
    assert result["status"] == "inactive"
    assert employee_repository.employees[0]["status"] == "inactive"
