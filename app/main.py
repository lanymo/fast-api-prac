from fastapi import FastAPI
from app.items.items_router import items_router
from contextlib import asynccontextmanager
from app.db import create_db_and_tables
from app.user.router import router as user_router


@asynccontextmanager
async def lifespan(FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan = lifespan)
app.include_router(router=items_router)
app.include_router(router=user_router)

#  uv run uvicorn main:app --reload