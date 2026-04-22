from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
from services import items as items_service  # 从服务层导入
from database import get_db
from schemas import ItemCreate, ItemUpdate, ItemResponse
from llm import chat_with_deepseek, LLMError

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.post("/items/", response_model=ItemResponse)
def create_new_item(item: ItemCreate, db: Session = Depends(get_db)):
    return items_service.create_item_service(db, item)


@app.put("/items/{item_id}", response_model=ItemResponse)
def update_existing_item(item_id: int, item: ItemUpdate, db: Session = Depends(get_db)):
    db_item = items_service.update_item_service(db, item_id, item)

    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    return db_item


@app.patch("/items/{item_id}", response_model=ItemResponse)
def patch_existing_item(item_id: int, item: ItemUpdate, db: Session = Depends(get_db)):
    db_item = items_service.patch_item_service(db, item_id, item)

    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    return db_item


@app.delete("/items/{item_id}", response_model=ItemResponse)
def delete_existing_item(item_id: int, db: Session = Depends(get_db)):
    db_item = items_service.delete_item_service(db, item_id)

    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    return db_item