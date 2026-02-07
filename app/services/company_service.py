from app.models.company_models import Company
from app.repositories.company_repository import CompanyRepository
from datetime import datetime
import re

class CompanyService:
    def __init__(self, company_repository: CompanyRepository):
        self.company_repository = company_repository

    def create_company(self, name: str) -> Company:
        if not name or not name.strip():
            raise ValueError("Company name cannot be empty")

        normalized_name = self._normalize_name(name)

        if self.company_repository.exists_by_normalized_name(normalized_name):
            raise ValueError("Company name already exists")
        
        company = Company(
            name=name.strip(),
            normalized_name=normalized_name,
            creation_date=datetime.now()
        )
        return self.company_repository.create(company)
    
    def list_companies(self):
        return self.company_repository.list_all()
    
    def _normalize_name(self, name: str) -> str:
        return re.sub(r"\s+", "", name.lower())