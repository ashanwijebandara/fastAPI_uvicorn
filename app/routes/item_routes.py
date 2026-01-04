from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.services.item_service import (
    get_all_items,
    get_item_by_id,
    create_item
)
from app.models.item import ItemCreate, ItemResponse

router = APIRouter()

@router.get("/", response_model=list[ItemResponse])
def read_items(db: Session = Depends(get_db)):
    return get_all_items(db)

@router.get("/{item_id}", response_model=ItemResponse)
def read_item(item_id: int, db: Session = Depends(get_db)):
    item = get_item_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.post("/", response_model=ItemResponse)
def add_item(item: ItemCreate, db: Session = Depends(get_db)):
    return create_item(db, item)
