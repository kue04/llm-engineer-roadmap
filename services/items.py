from sqlalchemy.orm import Session
from schemas import ItemCreate, ItemUpdate
import crud


def create_item_service(db: Session, item: ItemCreate):
    # 你可以在这里添加一些业务逻辑，校验，或者修改字段等
    # 比如添加额外的字段、验证价格区间等
    return crud.create_item(db, item)


def update_item_service(db: Session, item_id: int, item: ItemUpdate):
    # 这里可以加入一些业务逻辑，比如判断商品的库存、价格调整等
    return crud.update_item(db, item_id, item)


def patch_item_service(db: Session, item_id: int, item: ItemUpdate):
    # 如果是部分更新，可能需要更细化的检查
    return crud.patch_item(db, item_id, item)


def delete_item_service(db: Session, item_id: int):
    # 在删除商品时，也许需要执行一些额外的逻辑，比如记录日志
    return crud.delete_item(db, item_id)