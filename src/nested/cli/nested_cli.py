import os
import sys
import dotenv
import logging
import typer
import typing
import json
import tempfile
import subprocess
from dataclasses import asdict
from sqlmodel import SQLModel
from ..service import NestedDbService
import appbasics as apb
import nested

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

@app.command('showConstants')
def showConstants():
    log.info('IntEnum TaskType')
    for x in nested.model.TaskType:
        print(f'  {x.name:30s} ... {x.value}')
    log.info('IntEnum Status')
    for x in nested.model.Status:
        print(f'  {x.name:10s} ... {x.value}')
    log.info(f'IntEnum nested.model.Domain')
    for x in nested.model.Domain:
        print(f'  {x.name:10s} ... {x.value}')

@app.command('create')
def create(tableName: str, parent_id: int|None=None, 
           linkTableName: str|None=None,
           fieldValues: list[str]|None=None):
    if tableName not in dbService.tableNames():
        log.error(f'  Table {tableName} does not exist in the database')
    fields = decodeFields(fieldValues)
    table = dbService.getTable(tableName)
    inspection = apb.getTypeInspection(table.TCreate)
    opt_fields = inspection.requiredFieldNames()
    req_fields = inspection.optionalFieldNames()
    for fn in fields.keys():
        if fn in req_fields: req_fields.remove(fn)
        if fn in opt_fields: opt_fields.remove(fn)
    valid = True
    log.info(f'  req fields: {req_fields}, optional {opt_fields}')
    if len(req_fields)>0:
        log.warning(f'  Not all required fields are given. Fields not given are {req_fields}')
        valid = False
        for rfn in req_fields:
            bmfield = table.TCreate.model_fields.get(rfn)
            #log.info(f'  bmfield = {dir(bmfield)}')
            ftype = str
            if bmfield.annotation in (str, int, float, complex, bool):
                ftype = bmfield.annotation
            else:
                ftype = typing.get_args(bmfield.annotation)
                if ftype == ():
                    ftype = bmfield.annotation
                else:
                    ftype = ftype[0]
            value = ftype()
            fields[rfn] = value
            log.info(f'  set {rfn} as {value}, {ftype}')
    obj = table.TCreate(**fields)
    if not valid:
        log.info(f'  Create temporary file')
        tfile = open(f'create.json', mode='w', encoding='utf-8')# tempfile.TemporaryFile(mode='w', dir='.', suffix='.json')
        json.dump(obj.model_dump(), tfile, indent=2, ensure_ascii=False)
        tfile.close()
        log.info(f'  created temporary file {tfile.name}')
        proc = subprocess.run(['notepad.exe', tfile.name])
        with open(tfile.name, 'r', encoding='utf-8') as fin:
            data = json.load(fin)
            obj = table.TCreate(**data)
    parent = dbService
    dbService.create(tableName, obj, parent_id, linkTableName)

@app.command('update')
def update(tableName: str, id1: int, id2: int, fieldValues: list[str]|None=None):
    if tableName not in dbService.tableNames():
        log.error(f'  Table {tableName} does not exist in the database')
    fields = decodeFields(fieldValues)
    table = dbService.getTable(tableName)
    obj = table.TUpdate(**fields)
    dbService.update(tableName, id, obj)

@app.command('updateLink')
def updateLink(tableName: str, id1: int, id2: int, fieldValues: list[str]|None=None):
    if tableName not in dbService.linkTableNames():
        log.error(f'  Table {tableName} does not exist in the database')
    fields = decodeFields(fieldValues)
    table = dbService.getTable(tableName)
    obj = table.TUpdate(**fields)
    dbService.updateLink(tableName, id1, id2, obj)

@app.command('delete')
def delete(tableName: str, id: int):
    if tableName not in dbService.tableNames():
        log.error(f'  Table {tableName} does not exist in the database')
    obj = dbService.delete(tableName, id)

def printEntries(entries):
    for i, entry in enumerate(entries):
        print(f'  Entry [{i}]')
        for key in entry.model_fields.keys():
            print(f'    {key:10s}: {getattr(entry, key)}')

@app.command('getAreas')
def getAreas(activeOnly=True):
    objs = dbService.getAreas(activeOnly)
    log.info(f'getAreas returned {len(objs)} entries')
    printEntries(objs)

@app.command('getProjects')
def getProjects(area_id: int, activeOnly=True):
    area = dbService.get('area', area_id)
    objs = dbService.getProjects(area, activeOnly)
    log.info(f'getProjects returned {len(objs)} entries')
    printEntries(objs)
    
@app.command('getTasks')
def getTasks(project_id: int, activeOnly=True):
    project = dbService.get('project', project_id)
    objs = dbService.getTasks(project, activeOnly)
    log.info(f'getTasks returned {len(objs)} entries')
    printEntries(objs)
    
@app.command('getSubTasks')
def getSubTasks(task_id: int, activeOnly=True):
    task = dbService.get('task', task_id)
    objs = dbService.getSubTasks(task, activeOnly)
    log.info(f'getSubTasks returned {len(objs)} entries')
    printEntries(objs)
    
@app.command('getActivities')
def getActivities(task_id: int, activeOnly=True):
    task = dbService.get('task', task_id)
    objs = dbService.getActivities(task, activeOnly)
    log.info(f'getActivities returned {len(objs)} entries')
    printEntries(objs)
    
    
#------------------------------------------------------------------------------------
def main():
    logging.basicConfig(level=logging.INFO,
                        format='%(name)-20s %(levelname)-8s %(message)s')
    app()
