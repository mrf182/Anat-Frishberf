# server/routers/products.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import product
from schemas import product_schema
from database import get_db

router = APIRouter()

@router.post("/", response_model=product_schema.Product)
def create_product(prod: product_schema.ProductCreate, db: Session = Depends(get_db)):
    db_product = product.Product(**prod.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@router.get("/", response_model=list[product_schema.Product])
def read_products(db: Session = Depends(get_db)):
    return db.query(product.Product).all()
