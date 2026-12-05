
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root

def pre_order(node, result):
    if node:
        result.append(node.value)
        pre_order(node.left, result)
        pre_order(node.right, result)

def in_order(node, result):
    if node:
        in_order(node.left, result)
        result.append(node.value)
        in_order(node.right, result)

def post_order(node, result):
    if node:
        post_order(node.left, result)
        post_order(node.right, result)
        result.append(node.value)