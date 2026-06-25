from fastapi import APIRouter
from app.services.products_service import get_all_products

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/")
def list_products():
    return get_all_products()
