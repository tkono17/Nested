from fastapi import APIRouter
from . import (
    area, project, task, activity
)

api_router = APIRouter()
api_router.include_router(area.router)
api_router.include_router(project.router)
api_router.include_router(task.router)
api_router.include_router(activity.router)
