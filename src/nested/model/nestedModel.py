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

@dataclass(kw_only=True)
class Activity(Record):
    author: str 
    type: int
    comment: str | None = field(default=None)
    timeSpent: str | None = field(default=None)

@dataclass(kw_only=True)
class Task(Record, Scheduled):
    title: str
    author: str
    type: int
    status: int
    activities: list[Activity] = field(default_factory=list)
    timeSpent: str | None = field(default=None)
    subTasks: list['Task'] = field(default_factory=list)

@dataclass(kw_only=True)
class Project(Record, Scheduled):
    title: str
    author: str
    description: str = field(default='')
    status: int
    tasks: list[Task] = field(default_factory=list)

@dataclass(kw_only=True)
class Area(Record):
    name: str
    author: str
    domain: int
    description: str = field(default='')
    projects: list[Project] = field(default_factory=list)
