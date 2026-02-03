from typing import Optional
from pydantic import BaseModel, Field
from fastapi import APIRouter, HTTPException
from datetime import date

memo_router = APIRouter(prefix="/memos", tags=["memo"])

class TravelMemoCreate(BaseModel):
    title: str = Field(..., min_length=1, example="스페인 여행 1일차")
    content: str = Field(..., example="day 01 - short memo")
    location: str = Field(..., example="Granada, alhambra palace")
    country: str = Field(..., example="Spain")
    travel_date: date
    image_url: Optional[str] = None

class TravelMemoUpdate(BaseModel):
    title: str = Field(..., min_length=1)
    content: str
    location: str
    country: str
    travel_date: date
    image_url: Optional[str] = None

class TravelMemoPatch(BaseModel):
    title: Optional[str] = Field(None, min_length=1)
    content: Optional[str] = None
    location: Optional[str] = None
    country: Optional[str] = None
    travel_date: Optional[date] = None
    image_url: Optional[str] = None

travel_memos = []
next_id = 1

def filter_by_country(memos: list, country: str):
    return [m for m in memos if m.get("country") == country]

def filter_by_location(memos: list, location: str):
    return [m for m in memos if m.get("location") == location]

def filter_by_date_range(memos: list, date_from: date, date_to: date):
    return [m for m in memos if date_from <= m.get("travel_date") <= date_to]

def find_memo_by_id(memo_id: int):
    for memo in travel_memos:
        if memo.get("id") == memo_id:
            return memo
    return None

@memo_router.post(
    '',
    status_code=201,
    summary="메모 생성"
)
def create_memo(payload: TravelMemoCreate):
    global next_id
    memo = {"id": next_id, **payload.model_dump()}
    travel_memos.append(memo)
    next_id += 1
    return memo

@memo_router.get(
    '',
    status_code=200,
    summary="전체 메모 조회"
)
def get_memos(
    country: Optional[str] = None,
    location: Optional[str] = None,
    date_from: Optional[date] = None,
    date_to: Optional[date] = None
):
    results = travel_memos
    if country:
        results = filter_by_country(results, country)
    if location:
        results = filter_by_location(results, location)
    if date_from and date_to:
        results = filter_by_date_range(results, date_from, date_to)
    return results

@memo_router.get(
    '/{memo_id}',
    status_code=200,
    responses={404: {"description": "Memo not found"}},
    summary="단일 메모 조회"
)
def get_memo_by_id(memo_id: int):
    memo = find_memo_by_id(memo_id)
    if not memo:
        raise HTTPException(status_code=404, detail="Memo not found")
    return memo

@memo_router.put(
    '/{memo_id}',
    status_code=200,
    responses={404: {"description": "Memo not found"}},
    summary="메모 전체 수정"
)
def update_memo(memo_id: int, payload: TravelMemoUpdate):
    memo = find_memo_by_id(memo_id)
    if not memo:
        raise HTTPException(status_code=404, detail="Memo not found")
    memo.update(payload.model_dump())
    return memo

@memo_router.patch(
    '/{memo_id}',
    status_code=200,
    responses={404: {"description": "Memo not found"}},
    summary="메모 부분 수정"
)
def patch_memo(memo_id: int, payload: TravelMemoPatch):
    memo = find_memo_by_id(memo_id)
    if not memo:
        raise HTTPException(status_code=404, detail="Memo not found")
    update_data = payload.model_dump(exclude_unset=True)
    memo.update(update_data)
    return memo

@memo_router.delete(
    '/{memo_id}',
    status_code=204,
    responses={404: {"description": "Memo not found"}},
    summary="메모 삭제"
)
def delete_memo(memo_id: int):
    memo = find_memo_by_id(memo_id)
    if not memo:
        raise HTTPException(status_code=404, detail="Memo not found")
    travel_memos.remove(memo)
    return None