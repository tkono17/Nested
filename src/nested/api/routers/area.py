from fastapi import APIRouter, HTTPException
from nested.model.db.area import AreaPublic, AreaCreate, AreaUpdate
from nested.service import getDbService
from ..common import SessionDep

router = APIRouter(prefix="/area", tags=["Area"])
dbService = getDbService()

@router.post('/create', response_model=AreaPublic)
def create_area(data: AreaCreate, session: SessionDep):
    dbService = getDbService()
    return dbService.create('area', data)

@router.get('/', response_model=list[AreaPublic])
def get_areas(session: SessionDep, activeOnly=True):
    dbService = getDbService()
    return dbService.getAreas(activeOnly=activeOnly)

@router.patch('/{area_id}', response_model=AreaPublic)
def update_area(area_id: int, data: AreaUpdate, session: SessionDep):
    dbService = getDbService()
    return dbService.update('area', area_id, data)

@router.delete('/{area_id}')
def delete_area(area_id: int, session: SessionDep):
    dbService = getDbService()
    dbService.delete('area', area_id)
