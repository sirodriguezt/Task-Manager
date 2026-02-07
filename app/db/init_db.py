from sqlmodel import SQLModel
from app.db.database import engine

from app.models.company_models import Company
from app.models.employee_model import Employee
from app.models.project_model import Project
from app.models.task_model import Task

def init_db():
    SQLModel.metadata.create_all(engine)
