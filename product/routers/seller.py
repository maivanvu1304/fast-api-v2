
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session  
from typing import Annotated
from product import schema, models
from product.database import get_db

router = APIRouter(
    prefix="/sellers",
    tags=["sellers"],
    responses={404: {"description": "Not found"}},
)
@router.post("/sellers")
def create_seller(seller:schema.SellerCreate , db: Annotated[Session, Depends(get_db)]  ):
    new_seller = models.Seller(**seller.model_dump())
    db.add(new_seller)
    db.commit()
    db.refresh(new_seller)
    return new_seller