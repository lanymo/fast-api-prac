from fastapi import FastAPI, HTTPException, APIRouter
from pydantic import BaseModel
from typing import Optional
from app.items.items_router import items_router

app = FastAPI()


app.include_router(router=items_router)