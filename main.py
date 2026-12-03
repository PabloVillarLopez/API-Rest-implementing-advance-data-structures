from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def welcome():
    return ""

@app.post('/new_product')
def create_product():
    return ""

@app.get('/product/{id}')
def get_product_by_id(id: str):
    return ""

@app.post('/new_order')
def create_order():
    return ""

@app.get('/order/{id}')
def get_order_by_id(id: str):
    return ""

@app.put('/order/{id}')
def update_order(id: str):
    return ""

@app.delete('/order/{id}')
def delete_order(id: str):
    return ""

@app.get('/orders')
def show_all_orders():
    return ""

