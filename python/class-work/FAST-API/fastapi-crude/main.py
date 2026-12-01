from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from database import engine, Base,SessionLocal
from models import Product
from schema import ProductCreate
app = FastAPI()

Base.metadata.create_all(bind=engine)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "FastAPI CRUD API"}

@app.post("/products")
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):

        new_product = Product(
        name=product.name,
        price=product.price,
        quantity=product.quantity,
    )

