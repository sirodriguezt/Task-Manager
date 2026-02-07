from sqlmodel import Session, select
from app.models.task_model import Task

class TaskRepository:
    def __init__(self, session:Session): 
        self.session = session

    def create(self, task:Task) -> Task:
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task
    
    def update(self, task:Task) -> Task:
        self.session.commit()
        self.session.refresh(task)
        return task
    
    def list_by_project(self, company_id: str, project_id: str):
        statement = select(Task).where(
            Task.company_id == company_id,
            Task.project_id == project_id
        )
        return self.session.exec(statement).all()
    
    def list_by_company(self, company_id: str) -> list[Task]:
        statement = select(Task).where(
            Task.company_id == company_id,
        )
        return self.session.exec(statement).all()
    
    def get_by_id(self, task_id:str) -> Task | None:
        statement = select(Task).where(
            Task.task_id == task_id
        )
        return self.session.exec(statement).first()