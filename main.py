from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import binary_search_tree as bst

app = FastAPI()

products_root = None

@app.get('/')
def welcome():
    return "Welcome to the advanced data structures API"

class Product(BaseModel):
    id: int
    name: str
    price: float
    stock: int

class Order(BaseModel):
    id: int
    customer_name: str
    product_ids: List[int]

@app.post('/new_product')
def create_product(product: Product):
    global products_root
    product_dict = product.model_dump()
    products_root = bst.insert(products_root, product_dict)
    return {"message": "Product created", "product": product_dict}

@app.get('/product/{id}')
def get_product_by_id(id: int):
    product = bst.search(products_root, id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"message": "Product found", "Product": product}

@app.post('/new_order')
def create_order(order: Order):
    return ""

@app.get('/order/{id}')
def get_order_by_id(id: int):
    return ""

@app.put('/order/{id}')
def update_order(id: int, updated_order: Order):
    return ""

@app.delete('/order/{id}')
def delete_order(id: int):
    return ""

@app.get('/orders')
def show_all_orders():
    return ""

