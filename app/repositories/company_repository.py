from sqlmodel import Session, select
from app.models.company_models import Company

class CompanyRepository:
    def __init__(self, session: Session):
        self.session = session

    def create(self, company: Company) -> Company:
        self.session.add(company)
        self.session.commit()
        self.session.refresh(company)
        return company
    
    
    def exists_by_normalized_name(self, normalized_name: str) -> bool:
        statement = select(Company).where(
            Company.normalized_name == normalized_name
        )
        result = self.session.exec(statement).first()
        return result is not None
    
    def list_all(self) -> list[Company]:
        statement = select(Company)
        return self.session.exec(statement).all()

    def get_by_id(self, company_id: str) -> Company | None:
        return self.session.get(Company, company_id)