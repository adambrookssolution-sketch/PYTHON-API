from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter()


class Item(BaseModel):
    id: int
    name: str
    description: str | None = None


items_db: List[Item] = [
    Item(id=1, name="Item 1", description="First item"),
    Item(id=2, name="Item 2", description="Second item"),
    Item(id=3, name="Item 3", description="Third item"),
]


@router.get("/items", response_model=List[Item])
async def get_items():
    return items_db


@router.get("/items/{item_id}", response_model=Item)
async def get_item(item_id: int):
    for item in items_db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")


@router.post("/items", response_model=Item)
async def create_item(item: Item):
    items_db.append(item)
    return item
