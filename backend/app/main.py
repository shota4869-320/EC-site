from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import models
from app.core.config import ALLOWED_ORIGINS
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

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_origin_regex=r"http://(localhost|127\.0\.0\.1)(:\d+)?",
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(orders.router)
