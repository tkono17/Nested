from sqlmodel import SQLModel, Field
from typing import Optional
from nested.model.nestedModel import Record

class RecordBase(SQLModel):
  createTime: str | None = Field(default=None, index=True)
  updateTime: str | None = Field(default=None, index=True)

class Record(RecordBase, table=True):

class RecordPublic(RecordBase):
  id: int

class RecordCreate(RecordBase):
  pass

class RecordUpdate(RecordBase):
  createTime: str | None = None
  updateTime: str | None = None

