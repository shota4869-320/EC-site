from datetime import datetime
from typing import List

from pydantic import BaseModel


class OrderItemOut(BaseModel):
    product_id: int
    product_name: str
    quantity: int
    price: int
    subtotal: int


class OrderOut(BaseModel):
    id: int
    total: int
    created_at: datetime
    items: List[OrderItemOut]
