from fastapi import FastAPI
from app.memos.router import router as memo_router
from app.users.router import router as user_router
from contextlib import asynccontextmanager
from app.db import create_db_and_tables


@asynccontextmanager
async def lifespan(app):
    create_db_and_tables()
    yield

app = FastAPI(lifespan = lifespan) # 앱 생성
app.include_router(memo_router)
app.include_router(user_router)