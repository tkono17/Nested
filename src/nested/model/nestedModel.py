from dataclasses import dataclass

@dataclass
class Record:
    author: str
    timeCreated: str
    timeUpdated: str

class Activity(Record):
    type: str
    description: str
    timeSpent: str

class Task(Record):
    title: str
    type: str
    description: str
    assignee: str
    subTasks: list['Task']
    activities: list[Activity]
    timeEstimated: str
    timeSpent: str
    dateStarted: str
    dateDue: str
    dateCompleted: str

class Project(Record):
    name: str
    tasks: list[Task]
    dateStarted: str
    dateDue: str
    dateCompleted: str

class Area(Record):
    name: str
    projects: list[Project]

