from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.item import Item
from app.schemas.item import ItemCreate, ItemRead
from app.services.item_service import create_item, get_item, get_items

router = APIRouter()


@router.get("/", response_model=list[ItemRead])
def list_items(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return get_items(db, skip=skip, limit=limit)


@router.post("/", response_model=ItemRead)
def add_item(item: ItemCreate, db: Session = Depends(get_db)):
    return create_item(db, item)


@router.get("/{item_id}", response_model=ItemRead)
def read_item(item_id: int, db: Session = Depends(get_db)):
    item = get_item(db, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
