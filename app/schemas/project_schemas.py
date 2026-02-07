from pydantic import BaseModel
from typing import Optional

class CreateProjectRequest(BaseModel):
    name: str
    description: Optional[str]

class ProjectResponse(BaseModel):
    name: str
    project_id: str
    company_id: str
    description:str