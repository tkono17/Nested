from __future__ import annotations
from typing import Any
from sqlalchemy import Engine
from functools import partial
from appbasics import RdbAccess
from ..model import (
    Area, Project, Task, Activity,
    Status
)
from .repositories import (
    AreaRepository,
    ProjectRepository,
    TaskRepository,
    ActivityRepository,
)
from .linkRepositories import (
    AreaProjectLinkRepository,
    ProjectTaskLinkRepository,
    TaskActivityLinkRepository,
    TaskTaskLinkRepository,
)

class NestedDbService(RdbAccess):
    def __init__(self, engine: Engine = None):
        super().__init__()
        self.engine = engine
        self.links = {}
        self.init()

    def tableNames(self):
        return self.tables.keys()
    
    def init(self):
        self.tables['area'] = AreaRepository()
        self.tables['project'] = ProjectRepository()
        self.tables['task'] = TaskRepository()
        self.tables['activity'] = ActivityRepository()
        self.links['areaprojectlink'] = AreaProjectLinkRepository()
        self.links['projecttasklink'] = ProjectTaskLinkRepository()
        self.links['taskactivitylink'] = TaskActivityLinkRepository()
        self.links['tasktasklink'] = TaskTaskLinkRepository()

    def create(self, tableName: str, obj: Any, 
               parent_id: int|None=None, parentTableName: str|None=None) -> Any:
        repo = self.tables[tableName]
        obj = repo.create(obj, self.engine)
        linkName = None
        if parent_id is not None:
            linkName = None
            match (tableName, parentTableName):
                case 'project', _: linkName = 'areaprojectlink'
                case 'task', 'project': linkName = 'projecttasklink'
                case 'task', 'task': linkName = 'tasktasklink'
                case 'activity', _: linkName = 'taskactivitylink'
            if linkName is not None:
                linkrepo = self.links[linkName]
                linkrepo.createLink(parent_id, obj.id)
        return obj

    def update(self, tableName: str, id: int, obj: Any):
        repo = self.tables[tableName]
        obj = repo.update(id, obj, self.engine)
        return obj

    def delete(self, tableName, id):
        repo = self.tables[tableName]
        repo.delete(id, self.engine)
        return

    def getAreas(self, activeOnly=True) -> list[Area]:
        repo = self.tables['area']
        def modifier(statement):
            statement = statement.where(repo.TDb.status == Status.ACTIVE.value)
            return statement
        objs = repo.getall(self.engine)
        return objs

    def getProjects(self, area: Area, activeOnly=True) -> list[Project]:
        linkrepo = self.links['areaprojectlink']
        links = linkrepo.getLinks(area.id)
        repo = self.tables['project']
        obj = []
        for link in links:
            def modifier(statement):
                statement = statement.where(repo.TDb.id == link.project_id)
                return statement
            objs += repo.getall(modifier, self.engine)
        return objs

    def getTasks(self, project: Project, activeOnly=True) -> list[Task]:
        linkrepo = self.links['projecttasklink']
        links = linkrepo.getLinks(project.id)
        repo = self.tables['task']
        obj = []
        for link in links:
            def modifier(statement):
                statement = statement.where(repo.TDb.id == link.task_id)
                return statement
            objs += repo.getall(modifier, self.engine)
        return objs

    def getSubTasks(self, task: Task, activeOnly=True) -> list[Task]:
        linkrepo = self.links['tasktasklink']
        links = linkrepo.getLinks(task.id)
        repo = self.tables['task']
        obj = []
        for link in links:
            def modifier(statement):
                statement = statement.where(repo.TDb.id == link.child_task_id)
                return statement
            objs += repo.getall(modifier, self.engine)
        return objs

    def getActivities(self, task: Task, activeOnly=True) -> list[Activity]:
        linkrepo = self.links['taskactivitylink']
        links = linkrepo.getLinks(task.id)
        repo = self.tables['activity']
        obj = []
        for link in links:
            def modifier(statement):
                statement = statement.where(repo.TDb.id == link.activity_id)
                return statement
            objs += repo.getall(modifier, self.engine)
        return objs
