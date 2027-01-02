from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from appbasics import DbApp
from ..service import NestedDbService
from ..model import (
    Area, AreaPublic, AreaCreate, AreaUpdate,
)

# 許可するReactのオリジン（URL）を指定
origins = [
    "https://localhost:5173",  # React開発サーバーのデフォルト
    "https://127.0.0.1:5173",
    "http://localhost:5173",  # React開発サーバーのデフォルト
    "http://127.0.0.1:5173",
    "http://localhost",
    "*",
]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # すべてのHTTPメソッドを許可
    allow_headers=["*"],  # すべてのHTTPヘッダーを許可
)

dbService = NestedDbService()

@app.post('/area/create')
def area_create(data: AreaCreate) -> AreaPublic:
    tablename = 'area'
    dbService.create(tablename, data)

@app.post('/area/update/{ids}')
def area_update(id: int, data: AreaUpdate) -> AreaPublic:
    tablename = 'area'
    return dbapp.getall(tablename, id, data.model_dump(exclude_unset=True))

@app.get('/{tablename}/get/{id}')
def get(tablename: str, id: int):
    return dbapp.get(tablename, id)

@app.get('/{tablename}/getall')
def getall(tablename: str):
    return dbapp.getall(tablename)

@app.delete('/{tablename}/delete/{id}')
def delete(tablename: str, id: int):
    return dbapp.delete(tablename, id)


