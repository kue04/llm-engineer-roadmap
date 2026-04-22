from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


# 创建商品时，请求体要符合这个模型
class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    quantity: int = Field(..., gt=0)
    description: Optional[str] = None

class ItemUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1)
    price: Optional[float] = Field(None, gt=0)
    quantity: Optional[int] = Field(None, gt=0)
    description: Optional[str] = None

# 返回商品数据时，响应体要符合这个模型
class ItemResponse(BaseModel):
    id: int
    name: str
    price: float
    quantity: int
    description: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)


class ChatResponse(BaseModel):
    reply: str