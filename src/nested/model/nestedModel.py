from dataclasses import dataclass, field

@dataclass
class Activity:
    author: str = field(index=True)
    type: int = field(index=True)
    comment: str | None = field(default=None, index=True)
    timeSpent: str | None = field(default=None)
    createTime: str|None = field(default=None)
    updateTime: str|None = field(default=None)

@dataclass
class Task:
    title: str
    author: str
    type: int
    createTime: str|None = field(default=None)
    dueDate: str|None = field(default=None)
    timeEstimated: str | None = field(default=None)
    timeSpent: str | None = field(default=None)
    updateTime: str|None = field(default=None)
    startTime: str|None = field(default=None)
    endTime: str|None = field(default=None)
    parentTask: Task|None = field(default=None)
    activities: list[Activity] = field(default_factory=list)
    subTasks: list['Task'] = field(default_factory=list)

@dataclass
class Project:
    title: str
    author: str
    description: str = field(default='')
    createTime: str|None = field(default=None)
    dueDate: str|None = field(default=None)
    updateTime: str|None = field(default=None)
    startDate: str|None = field(default=None)
    endDate: str|None = field(default=None)
    tasks: list[Task] = field(default_factory=list)

@dataclass
class Area:
    name: str
    author: str
    domain: int
    description: str = field(default='')
    createTime: str|None = field(default=None)
    updateTime: str|None = field(default=None)
    projects: list[Project] = field(default_factory=list)
