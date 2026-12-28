from __future__ import annotations
from sqlalchemy import Engine

import appbasics as apb
from ..model import (
    AreaProjectLink, ProjectTaskLink, 
    TaskTaskLink, TaskActivityLink,
)

class AreaProjectLinkRepository(apb.LinkTableRepository):
    def __init__(self):
        super().__init__(AreaProjectLink)

    def createLink(self, parent_id: int, child_id: int, position: int|None = None):
        if position is None:
            links = self.getLinks(parent_id)
            positions = map(lambda x: x.project_id, links)
            position1 = max(positions) + 1
        obj = self.TDb(parent_id, child_id, position=position1)
        return self.create(obj, self.engine)

    def getLinks(self, parent_id: int):
        def modifier(statement):
            statement = statement.where(self.TDb.area_id == parent_id)
            return statement
        return self.get(modifier)

class ProjectTaskLinkRepository(apb.LinkTableRepository):
    def __init__(self):
        super().__init__(ProjectTaskLink)

    def createLink(self, parent_id: int, child_id: int, position: int|None = None):
        if position is None:
            links = self.getLinks(parent_id)
            positions = map(lambda x: x.project_id, links)
            position1 = max(positions) + 1
        obj = self.TDb(parent_id, child_id, position=position1)
        return self.create(obj, self.engine)

    def getLinks(self, parent_id: int):
        def modifier(statement):
            statement = statement.where(self.TDb.project_id == parent_id)
            return statement
        return self.get(modifier)

class TaskActivityLinkRepository(apb.LinkTableRepository):
    def __init__(self):
        super().__init__(TaskActivityLink)

    def createLink(self, parent_id: int, child_id: int, position: int|None = None):
        if position is None:
            links = self.getLinks(parent_id)
            positions = map(lambda x: x.project_id, links)
            position1 = max(positions) + 1
        obj = self.TDb(parent_id, child_id, position=position1)
        return self.create(obj, self.engine)

    def getLinks(self, parent_id: int):
        def modifier(statement):
            statement = statement.where(self.TDb.task_id == parent_id)
            return statement
        return self.get(modifier)

class TaskTaskLinkRepository(apb.LinkTableRepository):
    def __init__(self):
        super().__init__(TaskTaskLink)

    def createLink(self, parent_id: int, child_id: int, position: int|None = None):
        if position is None:
            links = self.getLinks(parent_id)
            positions = map(lambda x: x.project_id, links)
            position1 = max(positions) + 1
        obj = self.TDb(parent_id, child_id, position=position1)
        return self.create(obj, self.engine)

    def getLinks(self, parent_id: int):
        def modifier(statement):
            statement = statement.where(self.TDb.parent_task_id == parent_id)
            return statement
        return self.get(modifier)
