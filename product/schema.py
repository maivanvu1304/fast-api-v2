from pydantic import BaseModel
from datetime import datetime

class Product(BaseModel):
    name: str
    description: str
    price: float

class ProductCreate(Product):
    seller_id: int
    pass
class Seller(BaseModel):
    name: str
    email: str
    phone: str
class SellerCreate(Seller):
    pass

class SellerResponse(Seller):
    id: int
    class Config:
        orm_mode = True

class ProductResponse(Product):
    id: int
    seller: SellerResponse
    class Config:
        orm_mode = True

class Login(BaseModel):
    username: str
    password: str   

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: str | None = None






    