from sqlmodel import SQLModel, Field
from uuid import uuid4
from datetime import datetime

class Task(SQLModel, table=True):
    task_id:str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True,
        index=True
    )
    name:str = Field(
        nullable=False
    )
    description:str = Field(
        nullable=True
    )
    status:str = Field(
        default="pending",
        nullable=False
    )
    employee_id:str|None = Field(
        foreign_key="employee.id",
        index=True,
        default=None
    )
    project_id:str = Field(
        foreign_key="project.project_id",
        nullable=False,
        index=True
    )
    company_id:str = Field(
        foreign_key="company.company_id",
        nullable=False,
        index=True
    )
    created_at:datetime = Field(
        default_factory=datetime.now,
        nullable= False
    )
    completion_date: datetime|None = Field(
        default=None
    )

