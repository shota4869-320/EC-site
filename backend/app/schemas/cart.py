from typing import List

from pydantic import BaseModel, Field


class CartItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(default=1, ge=1)


class CartItemUpdate(BaseModel):
    quantity: int = Field(ge=0)


class CartItemOut(BaseModel):
    id: int
    product_id: int
    name: str
    price: int
    quantity: int
    stock: int
    subtotal: int


class CartOut(BaseModel):
    items: List[CartItemOut]
    total: int
