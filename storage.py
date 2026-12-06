import json
import os
import binary_search_tree as bst
from linked_list import OrderLinkedList

PRODUCTS_FILE = "products.json"
ORDERS_FILE = "orders.json"

def save_products(root):
    #Serializa el árbol de productos a JSON usando recorrido pre_order
    products_list = []
    bst.pre_order(root, products_list)
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
        json.dump(products_list, f, indent=4, ensure_ascii=False)

def load_products():
    #Deserializa products.json y reconstruye el bst
    root = None
    if not os.path.exists(PRODUCTS_FILE):
        return root

    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        products_list = json.load(f)
        for product in products_list:
            root = bst.insert(root, product)
    return root

def save_orders(orders_list: OrderLinkedList):
    #Serializa la lista enlazada de pedidos a JSON
    with open(ORDERS_FILE, "w", encoding="utf-8") as f:
        json.dump(orders_list.get_all(), f, indent=4, ensure_ascii=False)

def load_orders():
    #Deserializa orders.json y reconstruye la lista enlazada
    orders_list = OrderLinkedList()
    if not os.path.exists(ORDERS_FILE):
        return orders_list

    with open(ORDERS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
        for order in data:
            orders_list.append(order)
    return orders_list