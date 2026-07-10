from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models
from app.dependencies import get_current_user, get_db
from app.schemas.order import OrderItemOut, OrderOut

router = APIRouter(prefix="/api/orders", tags=["orders"])


def _to_order_out(order: models.Order) -> OrderOut:
    return OrderOut(
        id=order.id,
        total=order.total,
        created_at=order.created_at,
        items=[
            OrderItemOut(
                product_id=item.product_id,
                product_name=item.product_name,
                quantity=item.quantity,
                price=item.price,
                subtotal=item.price * item.quantity,
            )
            for item in order.items
        ],
    )


@router.post("/checkout", response_model=OrderOut, status_code=201)
def checkout(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    rows = (
        db.query(models.CartItem, models.Product)
        .join(models.Product, models.CartItem.product_id == models.Product.id)
        .filter(models.CartItem.user_id == current_user.id)
        .all()
    )
    if not rows:
        raise HTTPException(status_code=400, detail="カートが空です")

    for cart_item, product in rows:
        if cart_item.quantity > product.stock:
            raise HTTPException(status_code=400, detail=f"「{product.name}」の在庫が不足しています(在庫: {product.stock})")

    total = sum(product.price * cart_item.quantity for cart_item, product in rows)
    order = models.Order(user_id=current_user.id, total=total)
    db.add(order)
    db.flush()

    for cart_item, product in rows:
        db.add(
            models.OrderItem(
                order_id=order.id,
                product_id=product.id,
                product_name=product.name,
                quantity=cart_item.quantity,
                price=product.price,
            )
        )
        product.stock -= cart_item.quantity
        db.delete(cart_item)

    db.commit()
    db.refresh(order)
    return _to_order_out(order)


@router.get("/", response_model=List[OrderOut])
def list_orders(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    orders = (
        db.query(models.Order)
        .filter(models.Order.user_id == current_user.id)
        .order_by(models.Order.created_at.desc())
        .all()
    )
    return [_to_order_out(order) for order in orders]


@router.get("/{order_id}", response_model=OrderOut)
def get_order(order_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    order = (
        db.query(models.Order)
        .filter(models.Order.id == order_id, models.Order.user_id == current_user.id)
        .first()
    )
    if not order:
        raise HTTPException(status_code=404, detail="注文が見つかりません")
    return _to_order_out(order)
