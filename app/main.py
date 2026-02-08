from fastapi import FastAPI

from app.memos.router import router as memo_router

app = FastAPI() # 앱 생성

app.include_router(memo_router)