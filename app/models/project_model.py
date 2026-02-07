from sqlmodel import SQLModel, Field
from uuid import uuid4
from datetime import datetime

class Project(SQLModel, table=True):
    project_id:str = Field(
        default_factory= lambda: str(uuid4()),
        primary_key= True,
        index=True
    )
    name:str = Field(
        nullable=False
    )
    description:str = Field(
        nullable=True
    )
    company_id:str = Field(
        nullable=False,
        foreign_key="company.company_id",
        index=True
    )
    created_at:datetime = Field(
        default_factory=datetime.now,
        nullable= False
    )