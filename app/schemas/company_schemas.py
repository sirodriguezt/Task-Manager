from pydantic import BaseModel
from datetime import datetime

class CreateCompanyRequest(BaseModel):
    name: str

class CompanyResponse(BaseModel):
    name: str
    company_id: str
    creation_date: datetime