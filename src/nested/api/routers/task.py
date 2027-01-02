from fastapi import APIRouter, HTTPException
from nested.model.db.task import TaskPublic, TaskCreate, TaskUpdate
from nested.service import getDbService
from ..common import SessionDep
router = APIRouter(prefix="/task", tags=["Task"])

@router.post('/create', response_model=TaskPublic)
def create_task(data: TaskCreate, project_id: int,session: SessionDep):
    dbService = getDbService()
    return dbService.create('task', data, project_id, 'projecttasklink')

@router.get('/{project_id}', response_model=list[TaskPublic])
def get_tasks(project_id: int, session: SessionDep, activeOnly=True):
    dbService = getDbService()
    return dbService.getTasks(project_id, activeOnly=activeOnly)

@router.patch('/{task_id}', response_model=TaskPublic)
def update_task(task_id: int, data: TaskUpdate, session: SessionDep):
    dbService = getDbService()
    return dbService.update('Task', task_id, data)

@router.delete('/{task_id}')
def delete_task(task_id: int, session: SessionDep):
    dbService = getDbService()
    dbService.delete('task', task_id)
