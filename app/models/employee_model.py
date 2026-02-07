from sqlmodel import SQLModel, Field
from uuid import uuid4
from datetime import datetime

class Employee(SQLModel, table=True):
    id : str = Field(
        default_factory= lambda: str(uuid4()),
        primary_key= True,
        index= True
    )
    name : str = Field(
        nullable= False
    )
    dni : int = Field(
        nullable=False,
        unique=True,
        index=True
    )
    status : str = Field(
        default="active",
        nullable=False,
        index=True
    )
    company_id : str = Field(
        foreign_key= "company.company_id",
        nullable=False,
        index=True
    )
    created_at: datetime = Field(
        default_factory=datetime.now,
        nullable=False
    )