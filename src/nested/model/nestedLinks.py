from sqlmodel import SQLModel, Field

class AreaProjectLink(SQLModel, table=True):
    area_id: int = Field(primary_key=True, index=True)
    project_id: int = Field(primary_key=True, index=True)

class ProjectTaskLink(SQLModel, table=True, index=True):
    project_id: int = Field(primary_key=True, index=True)
    task_id: int = Field(primary_key=True, index=True)

class TaskTaskLink(SQLModel, table=True):
    parent_task_id: int = Field(primary_key=True, index=True)
    child_task_id: int = Field(primary_key=True, index=True)

class TaskActivityLink(SQLModel, table=True):
    task_id: int = Field(primary_key=True, index=True)
    activity_id: int = Field(primary_key=True, index=True)
