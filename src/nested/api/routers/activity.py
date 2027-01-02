from fastapi import APIRouter, HTTPException
from nested.model.db.activity import ActivityPublic, ActivityCreate, ActivityUpdate
from nested.service import getDbService
from ..common import SessionDep

router = APIRouter(prefix="/activity", tags=["Activity"])

@router.post('/create', response_model=ActivityPublic)
def create_activity(data: ActivityCreate, task_id: int,session: SessionDep):
    dbService = getDbService()
    return dbService.create('activity', data, task_id, 'taskactivitylink')

@router.get('/{task_id}', response_model=list[ActivityPublic])
def get_activities(task_id: int, session: SessionDep, activeOnly=True):
    dbService = getDbService()
    return dbService.getActivities(task_id, activeOnly=activeOnly)

@router.patch('/{activity_id}', response_model=ActivityPublic)
def update_activity(activity_id: int, data: ActivityUpdate, session: SessionDep):
    dbService = getDbService()
    return dbService.update('Activity', activity_id, data)

@router.delete('/{activity_id}')
def delete_activity(activity_id: int, session: SessionDep):
    dbService = getDbService()
    dbService.delete('activity', activity_id)
