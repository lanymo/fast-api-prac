from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import date
from typing import Optional

from app.week2.practice1 import router as practice1_router
from app.week2.practice2 import router as practice2_router
from app.week2.practice3 import router as practice3_router

app = FastAPI() # 앱 생성

travel_memos = []
next_id = 1

class TravelMemoCreate(BaseModel):
    title: str
    content: str
    location: str
    country: str
    travel_date: date
    image_url: Optional[str] = None


@app.post("/travel_memos")
def create_memo(payload: TravelMemoCreate):
    global next_id
    memo = {'id': next_id, **payload.model_dump()}
    travel_memos.append(memo)
    next_id += 1
    return memo

def filter_by_country(memos: list, country: str):
    return [m for m in memos if m.get("country") == country]
def filter_by_location(memos: list, location: str):
    return [m for m in memos if m.get("location") == location]
def filter_by_date_range(memos: list, date_from: date, date_to: date):
    return [m for m in memos if date_from <= m.get("travel_date") <= date_to] 


@app.get("/travel_memos")
async def get_memos(country: str | None = None,
                    location: str | None = None,
                    date_from: date | None = None,
                    date_to: date | None = None):
    results = travel_memos
    if country:
        results = filter_by_country(results, country)
    if location:
        results = filter_by_location(results, location)
    if date_from and date_to:
        results = filter_by_date_range(results, date_from, date_to)
    return results 

@app.get("/travel_memos/{memo_id}")
async def get_memo_by_id(memo_id: int):
    for memo in travel_memos:
        if memo.get('id') == memo_id:
            return memo
    raise HTTPException(status_code = 404, detail = "Not Found")


app.include_router(practice1_router)
app.include_router(practice2_router)
app.include_router(practice3_router)