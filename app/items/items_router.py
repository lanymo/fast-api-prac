from fastapi import FastAPI, HTTPException, APIRouter
from pydantic import BaseModel, Field
from typing import Optional


items_router = APIRouter(prefix="/items", tags=["items"])

class Item(BaseModel):
    id: int
    data: str
    price: int

items = [
    Item(id=1, data='apple', price=500),
    Item(id=2, data='banana', price= 1000),
    Item(id=3, data='cherry', price=2000)
]

class ItemCreate(BaseModel):
    data: str = Field(example = "orange")
    price: int = Field(ge = 0, example = "2000")

class ItemPut(BaseModel):
    data: str 
    price: int

class ItemPatch(BaseModel):
    data: Optional[str] = None
    price: Optional[int] = None


@items_router.post(path = '')
def create_item(payload: ItemCreate):
    item = Item(id = len(items) + 1, **payload.model_dump())
    items.append(item)
    return item

@items_router.get(path = '')
def get_items():
    return {"data": items}


@items_router.get(path = '/{item_id}')
def get_item_by_id(item_id: int):
    for item in items:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail='Item not found')

@items_router.delete(path = '/{item_id}')
def remove_item(item_id: int):
    for item in items:
        if item.id ==item_id:
            items.remove(item)
            return
    raise HTTPException(status_code=404, detail='item not found')

# put: 하나를 전체 다 바꾼다
# patch: 하나의 일부를 바꾼다

@items_router.put(path = '/{item_id}')
def update_item(payload: ItemPut, item_id: int):
    for item in items:
        if item.id == item_id:
            item.data = payload.data
            item.price = payload.price
            return item
    raise HTTPException(status_code = 404, detail = 'Item not found')

@items_router.patch(path = '/{item_id}')
def patch_item(payload: ItemPatch, item_id: int):
    for item in items:
        if item.id == item_id:
            if payload.data is not None:
                item.data = payload.data
            if payload.price is not None:
                item.price = payload.price
            return item
    raise HTTPException(status_code = 404, detail = 'Item not found')
