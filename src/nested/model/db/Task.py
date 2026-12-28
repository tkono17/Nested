from sqlmodel import SQLModel, Field
from typing import Optional, Any

class TaskBase(SQLModel):
  title: str = Field(index=True)
  author: str = Field(index=True)
  type: int = Field(index=True)
  status: int = Field(index=True)
  dueDate: str | None = Field(default=None, index=True)
  timeEstimated: str | None = Field(default=None, index=True)
  startTime: str | None = Field(default=None, index=True)
  endTime: str | None = Field(default=None, index=True)
  createTime: str | None = Field(default=None, index=True)
  updateTime: str | None = Field(default=None, index=True)
  timeSpent: str | None = Field(default=None, index=True)

class Task(TaskBase, table=True):
  id: Optional[int] = Field(primary_key=True, default=None)

class TaskPublic(TaskBase):
  id: int

class TaskCreate(TaskBase):
  pass

class TaskUpdate(TaskBase):
  title: str|None = None
  author: str|None = None
  type: int|None = None
  status: int|None = None
  dueDate: str | None|None = None
  timeEstimated: str | None|None = None
  startTime: str | None|None = None
  endTime: str | None|None = None
  createTime: str | None|None = None
  updateTime: str | None|None = None
  activities: list[nested.model.nestedModel.Activity]|None = None
  timeSpent: str | None|None = None

