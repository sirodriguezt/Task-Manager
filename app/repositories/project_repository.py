from sqlmodel import Session, select
from app.models.project_model import Project

class ProjectRepository:
    def __init__(self, session:Session):
        self.session = session

    def create(self, project:Project) -> Project:
        self.session.add(project)
        self.session.commit()
        self.session.refresh(project)
        return project
    list 
    def list_by_company(self, company_id:str) -> list[Project]:
        statement = select(Project).where(
            Project.company_id == company_id
        )
        return self.session.exec(statement).all()
    
    def project_belongs_to_company(self, project_id:str, company_id:str) -> bool:
        statement = select(Project).where(
            Project.project_id == project_id, Project.company_id == company_id
        )
        result = self.session.exec(statement).first()
        return result is not None