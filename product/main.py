from fastapi import FastAPI
from product import models
from product.database import engine
from product import models
app = FastAPI()

models.Base.metadata.create_all(bind=engine)
from product.routers import product, seller, login

app.include_router(product.router)
app.include_router(seller.router)
app.include_router(login.router)


