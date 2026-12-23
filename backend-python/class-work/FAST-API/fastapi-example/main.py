from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()

class product(BaseModel):
    name:str
    price:float
    quantity:int

@app.get("/")
def home():
    return{"message":"Hello FastApi"}

@app.get("/products")
def get_products():
    return [
        {
            "id":1,
            "name":"laptop",
            "price":50000
        },
        {
            "id":2,
            "name":"mobile",
            "price":20000
        }
    ]

@app.get("/products/{product_id}")
def get_products(product_id:int):
    pro= [
            {
                "id":1,
                "name":"laptop",
                "price":50000
            },
            {
                "id":2,
                "name":"mobile",
                "price":20000
            }
        ]
    
    k = [i for i in pro if i['id']==product_id]
    return k

@app.post("/products")
def create_product(product: product):
    return  {
        "message":"product created successfully",
        "product":product
    }

@app.put("/products/{product_id}")
def update_product(product_id:int,product:product):
    return{
        "message":"product update successfully",
        "id":product_id,
        "product":product
    }

@app.delete("/products/{product_id}")
def delete_product(product_id:int):
    return{
        "message":"product delete successfully",
        "id":product_id,
    }

 
