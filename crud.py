from sqlalchemy.orm import Session

from models import Item
from schemas import ItemCreate, ItemUpdate


def create_item(db: Session, item: ItemCreate):
    db_item = Item(
        name=item.name,
        price=item.price,
        quantity=item.quantity,
        description=item.description
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def get_items(db: Session):
    return db.query(Item).all()


def get_item_by_id(db: Session, item_id: int):
    return db.query(Item).filter(Item.id == item_id).first()


def update_item(db: Session, item_id: int, item: ItemCreate):
    db_item = get_item_by_id(db, item_id)

    if db_item is None:
        return None

    db_item.name = item.name
    db_item.price = item.price
    db_item.quantity = item.quantity
    db_item.description = item.description

    db.commit()
    db.refresh(db_item)
    return db_item

def patch_item(db: Session, item_id: int, item: ItemUpdate):
    db_item = get_item_by_id(db, item_id)

    if db_item is None:
        return None

    update_data = item.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_item, key, value)

    db.commit()
    db.refresh(db_item)
    return db_item

def delete_item(db: Session, item_id: int):
    db_item = get_item_by_id(db, item_id)

    if db_item is None:
        return None

    db.delete(db_item)
    db.commit()
    return db_item