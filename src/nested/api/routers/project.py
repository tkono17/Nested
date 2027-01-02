from fastapi import APIRouter, HTTPException
from nested.model.db.project import ProjectPublic, ProjectCreate, ProjectUpdate
from nested.service import getDbService
from ..common import SessionDep

router = APIRouter(prefix="/project", tags=["Project"])

@router.post('/create', response_model=ProjectPublic)
def create_project(data: ProjectCreate, area_id: int, session: SessionDep):
    dbService = getDbService()
    return dbService.create('project', data, area_id, 'areaprojectlink')

@router.get('/{area_id}', response_model=list[ProjectPublic])
def get_projects(area_id: int, session: SessionDep, activeOnly=True):
    dbService = getDbService()
    return dbService.getProjects(area_id, activeOnly=activeOnly)

@router.patch('/{project_id}', response_model=ProjectPublic)
def update_project(project_id: int, data: ProjectUpdate, session: SessionDep):
    dbService = getDbService()
    return dbService.update('Project', project_id, data)

@router.delete('/{project_id}')
def delete_project(project_id: int, session: SessionDep):
    dbService = getDbService()
    dbService.delete('project', project_id)
