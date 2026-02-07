from app.repositories.company_repository import CompanyRepository
from app.repositories.project_repository import ProjectRepository
from app.models.project_model import Project

class ProjectService:
    def __init__(self, company_repository:CompanyRepository, project_repository:ProjectRepository):
        self.company_repository = company_repository
        self.project_repository = project_repository

    def create_project(self, name:str, description:str, company_id:str):
        if not self.company_repository.get_by_id(company_id):
            raise ValueError("Company Not Found")
        
        if not name or not name.strip():
            raise ValueError("Name cannot be empty")
        
        project = Project(
            name=name.strip(), 
            description=description, 
            company_id=company_id
        )

        return self.project_repository.create(project)
    
    def list_projects(self, company_id:str):
        if not self.company_repository.get_by_id(company_id):
            raise ValueError("Company Not Found")
        
        return self.project_repository.list_by_company(company_id)