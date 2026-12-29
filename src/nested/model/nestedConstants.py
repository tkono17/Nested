from enum import IntEnum

class TaskType(IntEnum):
    DESIGN = 1
    DEVELOPMENT = 2
    TECHNICAL_INVESTIGATION = 3
    LITERATURE_SURVEY = 4
    THINKING = 5
    READING = 6
    WRITING = 7
    REVIEW = 8
    PRESENTATION = 9
    TEACHING = 10
    PREPARATION = 11
    MANAGEMENT = 12

class Status(IntEnum):
    READY = 1
    ACTIVE = 2
    DONE = 3
    STOPPED = 4

class Domain(IntEnum):
    PRIVATE = 1
    HOME = 2
    WORK = 3
    RESEARCH = 4
