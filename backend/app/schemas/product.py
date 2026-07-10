from pydantic import BaseModel


class ProductOut(BaseModel):
    id: int
    name: str
    description: str
    price: int
    stock: int
    category: str
    color: str

    model_config = {"from_attributes": True}
