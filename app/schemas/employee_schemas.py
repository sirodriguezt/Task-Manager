from pydantic import BaseModel
from typing import Literal

class CreateEmployeeRequest(BaseModel):
    name: str # solo con name como valido si ya existe(?)
    dni: int

class EmployeeResponse(BaseModel):
    name: str
    dni: int
    id: str
    status: Literal["active", "inactive"]
    company_id: str

class UpdateEmployeeStatusRequest(BaseModel):
    status: Literal["active", "inactive"]  # "active" | "inactive"
