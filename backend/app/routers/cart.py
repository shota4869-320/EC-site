from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models
from app.dependencies import get_current_user, get_db
from app.schemas.cart import CartItemCreate, CartItemOut, CartItemUpdate, CartOut

router = APIRouter(prefix="/api/cart", tags=["cart"])


def _build_cart_out(db: Session, user: models.User) -> CartOut:
    rows = (
        db.query(models.CartItem, models.Product)
        .join(models.Product, models.CartItem.product_id == models.Product.id)
        .filter(models.CartItem.user_id == user.id)
        .order_by(models.CartItem.id)
        .all()
    )
    items = [
        CartItemOut(
            id=cart_item.id,
            product_id=product.id,
            name=product.name,
            price=product.price,
            quantity=cart_item.quantity,
            stock=product.stock,
            subtotal=product.price * cart_item.quantity,
        )
        for cart_item, product in rows
    ]
    total = sum(item.subtotal for item in items)
    return CartOut(items=items, total=total)


@router.get("/", response_model=CartOut)
def get_cart(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return _build_cart_out(db, current_user)


@router.post("/add", response_model=CartOut)
def add_item(
    payload: CartItemCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    product = db.query(models.Product).filter(models.Product.id == payload.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="商品が見つかりません")

    cart_item = (
        db.query(models.CartItem)
        .filter(models.CartItem.user_id == current_user.id, models.CartItem.product_id == payload.product_id)
        .first()
    )
    new_quantity = (cart_item.quantity if cart_item else 0) + payload.quantity
    if new_quantity > product.stock:
        raise HTTPException(status_code=400, detail=f"在庫が不足しています(在庫: {product.stock})")

    if cart_item:
        cart_item.quantity = new_quantity
    else:
        cart_item = models.CartItem(user_id=current_user.id, product_id=payload.product_id, quantity=new_quantity)
        db.add(cart_item)
    db.commit()
    return _build_cart_out(db, current_user)


@router.patch("/items/{product_id}", response_model=CartOut)
def update_item(
    product_id: int,
    payload: CartItemUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    cart_item = (
        db.query(models.CartItem)
        .filter(models.CartItem.user_id == current_user.id, models.CartItem.product_id == product_id)
        .first()
    )
    if not cart_item:
        raise HTTPException(status_code=404, detail="カートに商品がありません")

    if payload.quantity == 0:
        db.delete(cart_item)
    else:
        product = db.query(models.Product).filter(models.Product.id == product_id).first()
        if payload.quantity > product.stock:
            raise HTTPException(status_code=400, detail=f"在庫が不足しています(在庫: {product.stock})")
        cart_item.quantity = payload.quantity
    db.commit()
    return _build_cart_out(db, current_user)


@router.delete("/items/{product_id}", response_model=CartOut)
def remove_item(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    cart_item = (
        db.query(models.CartItem)
        .filter(models.CartItem.user_id == current_user.id, models.CartItem.product_id == product_id)
        .first()
    )
    if cart_item:
        db.delete(cart_item)
        db.commit()
    return _build_cart_out(db, current_user)


@router.get("/total")
def total(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return {"total": _build_cart_out(db, current_user).total}
