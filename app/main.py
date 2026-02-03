from fastapi import FastAPI

from app.memo_router import memo_router

app = FastAPI() # 앱 생성

app.include_router(memo_router)