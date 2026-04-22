from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import declarative_base

# Base 是所有数据库模型的父类
Base = declarative_base()

# 这个类对应数据库里的一张表：items
class Item(Base):
    __tablename__ = "items"

    # id：主键，自增
    id = Column(Integer, primary_key=True, index=True)

    # 商品名称
    name = Column(String, index=True, nullable=False)

    # 商品价格
    price = Column(Float, nullable=False)

    # 商品数量
    quantity = Column(Integer, nullable=False)

    # 商品描述，可以为空
    description = Column(String, nullable=True)