from pydantic import BaseModel
from typing import Optional, Literal
from datetime import datetime

class CreateTaskRequest(BaseModel):
    name: str
    description: Optional[str]

class TaskResponse(BaseModel):
    task_id: str
    name: str
    description: str
    status: Literal["pending", "in_progress", "done"]
    employee_id: Optional[str]
    completion_date: Optional[datetime]

class AssignTaskRequest(BaseModel):
    employee_id: str

class CompleteTaskRequest(BaseModel):
    employee_id: str
