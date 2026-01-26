from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.week2.practice1 import router as practice1_router
from app.week2.practice2 import router as practice2_router
from app.week2.practice3 import router as practice3_router

app = FastAPI() # 앱 생성

# items = ['apple', 'banana', 'cherry']


# # 등록 순서로 우선순위 가짐

# @app.get("/") # 해당 path -> 요청 -> 받을 수 있도록 준비
# async def root():
#     return {"message": "Hello World"}

# # get 실습

# def search_item(q: str):
#     for item in items:
#         if item == q:
#             return {"result": "OK"}
#     return {"result": "Not OK"}

# def get_items():
#     return {"items": items}

# @app.get('/items')
# async def _items(q: str|None = None):
#     if q is not None:
#         return search_item(q)
#     return get_items()

# @app.get("/items/{item_id}")
# async def read_item(item_id: int):
#     if item_id < 0 or item_id >= len(items):
#         return {"error": "Item not found"}
#     return {"item": items[item_id]}


# Post 실습
items = [
    {'id': 1, 'data':'apple'},
    {'id': 2, 'data':'banana'},
    {'id': 3, 'data':'cherry'}
]
class ItemCreate(BaseModel):
    data: str

@app.post(path="/items")
def create_memo(payload: ItemCreate):
    item = {'id': len(items)+1, **payload.model_dump()}
    items.append(item)
    return item

@app.post("/items/{item}") # items/1 
async def create_item(item: str):
    return {"item": item}

# 상태 코드 -> 에러 처리

@app.get("/items/{item_id}")
def get_item_by_id(item_id: int):
    for item in items:
        if item.get('id') == item_id:
            return item
    raise HTTPException(status_code = 404, detail = "item not found")



app.include_router(practice1_router)
app.include_router(practice2_router)
app.include_router(practice3_router)