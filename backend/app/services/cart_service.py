from app.data.fake_db import CART, PRODUCTS
from app.schemas.cart import CartItem

def add_to_cart(item: CartItem):
    CART.append(item.dict())
    return {"message": "added"}

def get_total():
    total = sum(i["qty"] * next(p["price"] for p in PRODUCTS if p["id"] == i["product_id"]) for i in CART)
    return {"total": total}
