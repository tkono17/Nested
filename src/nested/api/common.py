from typing import Annotated
from fastapi import Depends
from sqlmodel import Session
from nested.service import NestedDbService, getDbService

def getSession() -> Session:
    dbService: NestedDbService = getDbService()
    return Session(dbService.engine)

SessionDep = Annotated[Session, Depends(getSession)]
