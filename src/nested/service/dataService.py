from __future__ import annotations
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
        self.init()

    def init(self):
        self.tables['area'] = AreaRepository()
        self.tables['project'] = ProjectRepository()
        self.tables['tasktype'] = TaskTypeRepository()
        self.tables['task'] = TaskRepository()
        self.tables['activity'] = ActivityRepository()
        self.links['areaprojectlink'] = AreaProjectLinkRepository()
        self.links['projecttasklink'] = ProjectTaskLinkRepository()
        self.links['taskactivitylink'] = TaskActivityLinkRepository()
        self.links['tasktasklink'] = TaskTaskLinkRepository()

        self.parentLinks = {
            'area': None,
            'project': 'areaprojectlink',
            'task': ('projecttasklink', 'tasktasklink'),
            'activity': 'taskactivitylink',
        }
        self.getAreaByName = partial(self.tables['area'].getByName, engine=self.engine)
        self.getProjectByName = partial(self.tables['project'].getByName, engine=self.engine)
        self.getTaskTypeByName = partial(self.tables['tasktype'].getByName, engine=self.engine)
        self.getTaskByProjectId = partial(self.tables['task'].getByProjectId, engine=self.engine)
        self.getTaskByParentId = partial(self.tables['task'].getByParentId, engine=self.engine)
        self.getActivityByTaskId = partial(self.tables['activity'].getByTaskId, engine=self.engine)

    def create(self, tableName. obj, parent=None):
        repo = self.tables[tableName]
        obj = repo.create(obj, self.engine)
        linkName = None
        if parent is not None:
            linkName = None
            match (tableName, type(parent)):
                case 'project', _: linkName - 'areaprojectlink'
                case 'task', Task: linkName = 'tasktasklink'
                case 'task', Project: linkName = 'projecttasklink'
                case 'activity', _: linkName = 'taskactivitylink'
            if linkName is not None:
                linkrepo = self.links[linkName]
                linkrepo.createLink(parent.id, obj.id)
        return obj

    def update(self, tableName, obj):
        repo = self.tables[tableName]
        obj = repo.update(obj.id, obj, self.engine)
        return obj

    def delete(self, tableName, obj):
        repo = self.tables[tableName]
        repo.delete(obj.id, self.engine)
        return

    def getAreas(self, activeOnly=True) -> list[Area]:
        repo = self.tables['area']
        def modifier(statement):
            statement = statement.where(repo.TDb.status == Status.ACTIVE)
            return statement
        objs = repo.getall(modifier, self.engine)
        return objs

    def getProjects(self, area: Area, activeOnly=True) -> list[Project]:
        linkrepo = None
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
        pass

    def getSubTasks(self, task: Task, activeOnly=True) -> list[Task]:
        pass

    def getActivities(self, task: Task, activeOnly=True) -> list[Activity]:
        pass
