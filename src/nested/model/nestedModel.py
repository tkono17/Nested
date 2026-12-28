from dataclasses import dataclass, field

@dataclass
class Record:
    createTime: str|None = field(default=None)
    updateTime: str|None = field(default=None)

@dataclass
class Scheduled:
    dueDate: str|None = field(default=None)
    timeEstimated: str | None = field(default=None)
    startTime: str|None = field(default=None)
    endTime: str|None = field(default=None)

@dataclass
class Activity(Record, kw_only=True):
    author: str = field(index=True)
    type: int = field(index=True)
    comment: str | None = field(default=None, index=True)
    timeSpent: str | None = field(default=None)

@dataclass
class Task(Redord, Scheduled, kw_only=True):
    title: str
    author: str
    type: int
    status: int
    activities: list[Activity] = field(default_factory=list)
    timeSpent: str | None = field(default=None)
    parentTask: Task|None = field(default=None)
    subTasks: list['Task'] = field(default_factory=list)

@dataclass
class Project(Record, Scheduled, kw_only=True):
    title: str
    author: str
    description: str = field(default='')
    status: int
    tasks: list[Task] = field(default_factory=list)

@dataclass
class Area:
    name: str
    author: str
    domain: int
    description: str = field(default='')
    projects: list[Project] = field(default_factory=list)
