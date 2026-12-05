
class Node:
    def __init__(self, product):
        self.product = product
        self.left = None
        self.right = None

def insert(root, product):
    if root is None:
        return Node(product)
    
    if product["id"] < root.product["id"]:
        root.left = insert(root.left, product)
    elif product["id"] > root.product["id"]:
        root.right = insert(root.right, product)
    else:
        #Si el id ya existiera, actualizamos los datos del producto
        root.product = product
    return root

def search(root, product_id):
    if root is None:
        return None

    #Buscamos en raíz
    if product_id == root.product["id"]:
        return root.product

    #Buscamos en nodo izquierdo
    if product_id < root.product["id"]:
        return search(root.left, product_id)

    #Buscamos en nodo derecho
    return search(root.right, product_id)

def pre_order(node, result):
    if node:
        result.append(node.product)
        pre_order(node.left, result)
        pre_order(node.right, result)

def in_order(node, result):
    if node:
        in_order(node.left, result)
        result.append(node.product)
        in_order(node.right, result)

def post_order(node, result):
    if node:
        post_order(node.left, result)
        post_order(node.right, result)
        result.append(node.product)