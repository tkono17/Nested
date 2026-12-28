from sqlmodel import SQLModel, Field
from typing import Optional

class ProjectBase(SQLModel):
  title: str = Field(index=True)
  author: str = Field(index=True)
  status: int = Field(index=True)
  dueDate: str | None = Field(default=None, index=True)
  timeEstimated: str | None = Field(default=None, index=True)
  startTime: str | None = Field(default=None, index=True)
  endTime: str | None = Field(default=None, index=True)
  createTime: str | None = Field(default=None, index=True)
  updateTime: str | None = Field(default=None, index=True)
  description: str = Field(default='', index=True)

class Project(ProjectBase, table=True):
  id: Optional[int] = Field(primary_key=True, default=None)

class ProjectPublic(ProjectBase):
  id: int

class ProjectCreate(ProjectBase):
  pass

class ProjectUpdate(ProjectBase):
  title: str|None = None
  author: str|None = None
  status: int|None = None
  dueDate: str | None|None = None
  timeEstimated: str | None|None = None
  startTime: str | None|None = None
  endTime: str | None|None = None
  createTime: str | None|None = None
  updateTime: str | None|None = None
  description: str|None = None
  tasks: list[nested.model.nestedModel.Task]|None = None

