from fastapi import FastAPI

from app.routes.company_routes import router as company_router
from app.routes.employee_routes import router as employee_router
from app.routes.project_routes import router as project_router
from app.routes.task_routes import router as task_router 
from app.routes.task_routes import task_actions_router as task_actions_router

from app.db.database import engine
from app.models.company_models import Company
from sqlmodel import SQLModel
from app.db.init_db import init_db

async def lifespan(app: FastAPI):
    # STARTUP
    init_db()
    yield
    # SHUTDOWN (por ahora nada)

app = FastAPI(title='Task Manager API', lifespan=lifespan)

app.include_router(company_router)
app.include_router(employee_router)
app.include_router(project_router)
app.include_router(task_router)
app.include_router(task_actions_router)

@app.get('/')
def read_root():
    return {"welcome": "Welcome to task manager"}

