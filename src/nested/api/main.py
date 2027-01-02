print('Start FastAPI server')
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from nested.service import NestedDbService, setDbService
from .routers import api_router

dbService = NestedDbService()
print('Connect to DB using .env')
dbService.connectDb()
setDbService(dbService)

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
app.include_router(api_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # すべてのHTTPメソッドを許可
    allow_headers=["*"],  # すべてのHTTPヘッダーを許可
)
