from .dataService import NestedDbService

nestedDbService: NestedDbService | None = None

def setDbService(service: NestedDbService):
    global nestedDbService
    nestedDbService = service

def getDbService() -> NestedDbService|None:
    global nestedDbService
    return nestedDbService
