from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
from schemas import ItemCreate, ItemResponse, ItemUpdate
from database import get_db

router = APIRouter()


@router.post("/items/", response_model=ItemResponse)
def create_new_item(item: ItemCreate, db: Session = Depends(get_db)):
    return crud.create_item(db, item)


@router.get("/items/", response_model=list[ItemResponse])
def read_items(db: Session = Depends(get_db)):
    return crud.get_items(db)


@router.get("/items/{item_id}", response_model=ItemResponse)
def read_item_by_id(item_id: int, db: Session = Depends(get_db)):
    db_item = crud.get_item_by_id(db, item_id)

    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    return db_item


@router.put("/items/{item_id}", response_model=ItemResponse)
def update_existing_item(item_id: int, item: ItemCreate, db: Session = Depends(get_db)):
    db_item = crud.update_item(db, item_id, item)

    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    return db_item


@router.patch("/items/{item_id}", response_model=ItemResponse)
def patch_existing_item(item_id: int, item: ItemUpdate, db: Session = Depends(get_db)):
    db_item = crud.patch_item(db, item_id, item)

    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    return db_item


@router.delete("/items/{item_id}", response_model=ItemResponse)
def delete_existing_item(item_id: int, db: Session = Depends(get_db)):
    db_item = crud.delete_item(db, item_id)

    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    return db_item