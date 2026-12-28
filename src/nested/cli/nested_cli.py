import os
import sys
import dotenv
import logging
import typer
from sqlmodel import SQLModel
from ..service import NestedDbService
import appbasics as apb

log = logging.getLogger(__name__)
app = typer.Typer()

dbService = NestedDbService()
dotenv.load_dotenv('.env')
if 'DB_URL' in os.environ:
    db_url = os.environ['DB_URL']
    dbService.connectDb(db_url)
else:
    log.error(f'DB_URL env. variable is not defined')
    sys.exit(-1)

@app.command('initTables')
def initTables():
    SQLModel.metadata.create_all(dbService.engine)

def decodeFields(fieldValues: list[str]|None):
    fields = {}
    if fieldValues is not None:
        for fvalue in fieldValues:
            i = fvalue.find('=')
            if i > 0:
                key, value = fvalue[0:i], apb.valueTyped(fvalue[i+1:])
                fields[key] = value
    return fields

@app.command('create')
def create(tableName: str, parent_id: int|None=None, 
           fieldValues: list[str]|None=None):
    if tableName not in dbService.tableNames():
        log.error(f'  Table {tableName} does not exist in the database')
    fields = decodeFields(fieldValues)
    table = dbService.getTable(tableName)
    dbService.create(tableName, table.TCreate(**fields), parent_id)

@app.command('update')
def update(tableName: str, id: int, fieldValues: list[str]|None=None):
    if tableName not in dbService.tableNames():
        log.error(f'  Table {tableName} does not exist in the database')
    fields = decodeFields(fieldValues)
    table = dbService.getTable(tableName)
    obj = table.TUpdate(**fields)
    obj.id = id
    dbService.update(tableName, table.TUpdate(**kwargs))

@app.command('delete')
def delete(tableName: str, id: int):
    if tableName not in dbService.tableNames():
        log.error(f'  Table {tableName} does not exist in the database')
    obj = dbService.delete(tableName, id)

@app.command('getAreas')
def getAreas(activeOnly=True):
    objs = dbService.getAreas(activeOnly)
    log.info(f'getAreas returned {len(objs)} entries')
    for obj in objs:
        log.info(f'  {obj}')

@app.command('getProjects')
def getProjects(area_id: int, activeOnly=True):
    area = dbService.get('area', area_id)
    objs = dbService.getProjects(area, activeOnly)
    log.info(f'getProjects returned {len(objs)} entries')
    for obj in objs:
        log.info(f'  {obj}')
    
@app.command('getTasks')
def getTasks(project_id: int, activeOnly=True):
    project = dbService.get('project', project_id)
    objs = dbService.getTasks(project, activeOnly)
    log.info(f'getTasks returned {len(objs)} entries')
    for obj in objs:
        log.info(f'  {obj}')
    
@app.command('getSubTasks')
def getSubTasks(task_id: int, activeOnly=True):
    task = dbService.get('task', task_id)
    objs = dbService.getSubTasks(task, activeOnly)
    log.info(f'getSubTasks returned {len(objs)} entries')
    for obj in objs:
        log.info(f'  {obj}')
    
@app.command('getActivities')
def getActivities(task_id: int, activeOnly=True):
    task = dbService.get('task', task_id)
    objs = dbService.getActivities(task, activeOnly)
    log.info(f'getActivities returned {len(objs)} entries')
    for obj in objs:
        log.info(f'  {obj}')
    
    
#------------------------------------------------------------------------------------
def main():
    logging.basicConfig(level=logging.INFO,
                        format='%(name)-20s %(levelname)-8s %(message)s')
    app()
