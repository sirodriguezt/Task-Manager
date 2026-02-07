from datetime import datetime
from uuid import uuid4

from sqlmodel import SQLModel, Field #clase base y configuracion de cols
from app.db.base import SQLModel

class Company(SQLModel, table=True): #sin table solo seria un schema
    company_id: str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True,
        index=True
        )
    name: str = Field(nullable=False) #exige valor 
    normalized_name: str = Field(
        nullable=False,
        unique=True,
        index=True
        )
    creation_date: datetime = Field(default_factory=datetime.now)


