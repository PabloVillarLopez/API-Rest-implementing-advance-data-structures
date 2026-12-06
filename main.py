from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
import binary_search_tree as bst
from linked_list import OrderLinkedList
import storage

app = FastAPI()

products_root = storage.load_products()
orders_list = storage.load_orders()

@app.get('/')
def welcome():
    return "Welcome to the advanced data structures API"

class Product(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=1)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)

class Order(BaseModel):
    id: int = Field(gt=0)
    customer_name: str = Field(min_length=1)
    product_ids: List[int] = Field(min_length=1)

@app.post('/new_product')
def create_product(product: Product):
    global products_root
    product_dict = product.model_dump()
    products_root = bst.insert(products_root, product_dict)
    storage.save_products(products_root)
    return {"message": "Product created", "Product": product_dict}

@app.get('/product/{id}')
def get_product_by_id(id: int):
    product = bst.search(products_root, id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"message": "Product found", "Product": product}

@app.post('/new_order')
def create_order(order: Order):
    #Evitamos IDs de pedidos duplicados
    if orders_list.search(order.id) is not None:
        raise HTTPException(status_code=400, detail="Order ID already exists")

    #Comprobamos que los productos del pedido existan en el bst
    for product_id in order.product_ids:
        if bst.search(products_root, product_id) is None:
            raise HTTPException(status_code=400, detail=f"Product ID {product_id} doesn't exist")

    order_dict = order.model_dump()
    orders_list.append(order_dict)
    storage.save_orders(orders_list)
    return {"message": "Order created", "Order": order_dict}

@app.get('/order/{id}')
def get_order_by_id(id: int):
    order = orders_list.search(id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"message": "Order found", "Order": order}

@app.put('/order/{id}')
def update_order(id: int, updated_order: Order):
    #Primero comprobamos que los productos también existen en el bst
    for product_id in updated_order.product_ids:
        if bst.search(products_root, product_id) is None:
            raise HTTPException(status_code=400, detail=f"Product ID {product_id} doesn't exist")

    updated_dict = updated_order.model_dump()
    if not orders_list.update(id, updated_dict):
        raise HTTPException(status_code=404, detail="Order not found")

    storage.save_orders(orders_list)
    return {"message": "Order updated", "Order": updated_dict}

@app.delete('/order/{id}')
def delete_order(id: int):
    if not orders_list.delete(id):
        raise HTTPException(status_code=404, detail="Order not found")

    storage.save_orders(orders_list)
    return {"message": "Order deleted", "Order_id": id}

@app.get('/orders')
def show_all_orders():
    return {"Orders": orders_list.get_all()}

