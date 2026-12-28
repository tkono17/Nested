from sqlmodel import SQLModel, Field
from typing import Optional

class ScheduledBase(SQLModel):
  dueDate: str | None = Field(default=None, index=True)
  timeEstimated: str | None = Field(default=None, index=True)
  startTime: str | None = Field(default=None, index=True)
  endTime: str | None = Field(default=None, index=True)

class Scheduled(ScheduledBase, table=True):

class ScheduledPublic(ScheduledBase):
  id: int

class ScheduledCreate(ScheduledBase):
  pass

class ScheduledUpdate(ScheduledBase):
  dueDate: str | None = None
  timeEstimated: str | None = None
  startTime: str | None = None
  endTime: str | None = None

