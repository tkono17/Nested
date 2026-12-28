from sqlmodel import SQLModel, Field
from typing import Optional

class AreaBase(SQLModel):
  name: str = Field(index=True)
  author: str = Field(index=True)
  domain: int = Field(index=True)
  createTime: str | None = Field(default=None, index=True)
  updateTime: str | None = Field(default=None, index=True)
  description: str = Field(default='', index=True)

class Area(AreaBase, table=True):
  id: Optional[int] = Field(primary_key=True, default=None)

class AreaPublic(AreaBase):
  id: int

class AreaCreate(AreaBase):
  pass

class AreaUpdate(AreaBase):
  name: str|None = None
  author: str|None = None
  domain: int|None = None
  createTime: str | None|None = None
  updateTime: str | None|None = None
  description: str|None = None
  projects: list[nested.model.nestedModel.Project]|None = None

