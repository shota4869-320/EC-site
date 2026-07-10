from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app import models
from app.data.seed import seed_products
from app.database import Base, SessionLocal, engine
from app.routers import auth, cart, orders, products

Base.metadata.create_all(bind=engine)

db = SessionLocal()
try:
    seed_products(db)
finally:
    db.close()

app = FastAPI(title="EC Site API")

app.include_router(auth.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(orders.router)

STATIC_DIR = Path(__file__).resolve().parent / "static"
app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="static")
