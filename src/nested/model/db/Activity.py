from sqlmodel import SQLModel, Field
from typing import Optional

class ActivityBase(SQLModel):
  author: str = Field(index=True)
  type: int = Field(index=True)
  createTime: str | None = Field(default=None, index=True)
  updateTime: str | None = Field(default=None, index=True)
  comment: str | None = Field(default=None, index=True)
  timeSpent: str | None = Field(default=None, index=True)

class Activity(ActivityBase, table=True):
  id: Optional[int] = Field(primary_key=True, default=None)

class ActivityPublic(ActivityBase):
  id: int

class ActivityCreate(ActivityBase):
  pass

class ActivityUpdate(ActivityBase):
  author: str|None = None
  type: int|None = None
  createTime: str | None|None = None
  updateTime: str | None|None = None
  comment: str | None|None = None
  timeSpent: str | None|None = None

