from sqlmodel import SQLModel, Field

class DomainAreaLink(SQLModel, table=True):
    domain_id: int = Field(primary_key=True, index=True)
    area_id: int = Field(primary_key=True, index=True)
    position: int | None = Field(index=True, default=None)

class AreaProjectLink(SQLModel, table=True):
    area_id: int = Field(primary_key=True, index=True)
    project_id: int = Field(primary_key=True, index=True)
    position: int | None = Field(index=True, default=None)

class ProjectTaskLink(SQLModel, table=True):
    project_id: int = Field(primary_key=True, index=True)
    task_id: int = Field(primary_key=True, index=True)
    position: int | None = Field(index=True, default=None)

class TaskTaskLink(SQLModel, table=True):
    parent_task_id: int = Field(primary_key=True, index=True)
    child_task_id: int = Field(primary_key=True, index=True)
    position: int | None = Field(index=True, default=None)

class TaskActivityLink(SQLModel, table=True):
    task_id: int = Field(primary_key=True, index=True)
    activity_id: int = Field(primary_key=True, index=True)
    position: int | None = Field(index=True, default=None)

class PositionUpdate:
    position: int
