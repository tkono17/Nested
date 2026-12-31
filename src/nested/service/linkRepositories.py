from __future__ import annotations
import logging
from sqlalchemy import Engine
from sqlmodel import Session

import appbasics as apb
from ..model import (
    AreaProjectLink, ProjectTaskLink, 
    TaskTaskLink, TaskActivityLink,
)

log = logging.getLogger(__name__)

class AreaProjectLinkRepository(apb.LinkTableRepository):
    def __init__(self):
        super().__init__(AreaProjectLink)

    def createLink(self, parent_id: int, child_id: int, engine: Engine, position: int|None = None):
        if position is None:
            links = self.getLinks(parent_id, engine)
            positions = list(map(lambda x: x.project_id, links))
            log.info(f'  positions: {positions}, parent: {parent_id}')
            position1 = 1 if len(positions)==0 else max(positions) + 1
        obj = self.TDb(area_id=parent_id, project_id=child_id, position=position1)
        return self.create(obj, engine)

    def getLinks(self, parent_id: int, engine: Engine):
        def modifier(statement):
            statement = statement.where(self.TDb.area_id == parent_id)
            return statement
        return self.getall(engine, modifier)

    def updateLink(self, id1: int, id2: int, obj: TUpdate, engine: Engine):
        def modifier(statement):
            statement = statement.where(self.TDb.area_id == id1)\
                .where(self.TDb.project_id == id2)
            return statement
        link = self.getone(engine, modifier)
        if link is not None:
            update_data = obj.model_dump(exclude_unset=True)
            link.sqlmodel_update(update_data)
            with Session(engine) as session:
                session.add(link)
                session.commit()
                session.refresh(link)
        return link

class ProjectTaskLinkRepository(apb.LinkTableRepository):
    def __init__(self):
        super().__init__(ProjectTaskLink)

    def createLink(self, parent_id: int, child_id: int, engine: Engine, position: int|None = None):
        if position is None:
            links = self.getLinks(parent_id, engine)
            positions = map(lambda x: x.project_id, links)
            position1 = max(positions) + 1
        obj = self.TDb(parent_id, child_id, position=position1)
        return self.create(obj, engine)

    def getLinks(self, parent_id: int, engine: Engine):
        def modifier(statement):
            statement = statement.where(self.TDb.project_id == parent_id)
            return statement
        return self.getall(engine, modifier)

class TaskActivityLinkRepository(apb.LinkTableRepository):
    def __init__(self):
        super().__init__(TaskActivityLink)

    def createLink(self, parent_id: int, child_id: int, engine: Engine, position: int|None = None):
        if position is None:
            links = self.getLinks(parent_id, engine)
            positions = map(lambda x: x.project_id, links)
            position1 = max(positions) + 1
        obj = self.TDb(parent_id, child_id, position=position1)
        return self.create(obj, engine)

    def getLinks(self, parent_id: int, engine: Engine):
        def modifier(statement):
            statement = statement.where(self.TDb.task_id == parent_id)
            return statement
        return self.getall(engine, modifier)

class TaskTaskLinkRepository(apb.LinkTableRepository):
    def __init__(self):
        super().__init__(TaskTaskLink)

    def createLink(self, parent_id: int, child_id: int, engine: Engine, position: int|None = None):
        if position is None:
            links = self.getLinks(parent_id, engine)
            positions = map(lambda x: x.project_id, links)
            position1 = max(positions) + 1
        obj = self.TDb(parent_id, child_id, position=position1)
        return self.create(obj, engine)

    def getLinks(self, parent_id: int, engine: Engine):
        def modifier(statement):
            statement = statement.where(self.TDb.parent_task_id == parent_id)
            return statement
        return self.getall(engine, modifier)
