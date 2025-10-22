from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session  
from typing import Annotated
from product import schema, models
from product.database import get_db
from product.routers.login import get_current_user

router = APIRouter(
    prefix="/products",
    tags=["products"],
    responses={404: {"description": "Not found"}},
)
@router.post("/products", response_model=schema.ProductResponse)
def create_product(product:schema.ProductCreate , db: Annotated[Session, Depends(get_db)]  ):
    new_product = models.Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@router.get("/products/{product_id}", response_model=schema.ProductResponse)
def get_product(product_id: int, db: Annotated[Session, Depends(get_db)]):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.get("/products", response_model=list[schema.ProductResponse])
def get_products(db: Annotated[Session, Depends(get_db)], current_user: models.User = Depends(get_current_user)):
    products = db.query(models.Product).all()
    return products

@router.delete("/products/{product_id}")
def delete_product(product_id: int, db: Annotated[Session, Depends(get_db)]):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(product)
    db.commit()
    return {"detail": "Product deleted"}