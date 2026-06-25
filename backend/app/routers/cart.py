from fastapi import APIRouter
from app.services.cart_service import add_to_cart, get_total
from app.schemas.cart import CartItem

router = APIRouter(prefix="/cart", tags=["cart"])

@router.post("/add")
def add_item(item: CartItem):
    return add_to_cart(item)

@router.get("/total")
def total():
    return get_total()
