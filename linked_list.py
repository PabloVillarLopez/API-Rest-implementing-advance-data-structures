class OrderNode:
    def __init__(self, order: dict):
        self.order = order
        self.next = None

class OrderLinkedList:
    def __init__(self):
        self.head = None

    def append(self, order: dict):
        new_node = OrderNode(order)
        #caso 1: lista vacía
        if self.head is None:
            self.head = new_node
            return

        #caso 2: ya hay pedidos
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node


    def search(self, order_id: int):
        current = self.head
        while current is not None:
            if current.order["id"] == order_id:
                return current.order
            current = current.next

        return None

    def update(self, order_id: int, updated_order: dict):
        current = self.head
        while current is not None:
            if current.order["id"] == order_id:
                updated_order["id"] = order_id
                current.order = updated_order
                return True
            current = current.next

        return False

    def delete(self, order_id: int):
        current = self.head
        previous = None

        while current is not None:
            if current.order["id"] == order_id:
                #caso 1: el nodo a eliminar no tiene nodo anterior, es el primero
                if previous is None:
                    self.head = current.next
                #caso 2: el nodo tiene nodo anterior y hacemos que salte por encima del nodo borrado
                else:
                    previous.next = current.next
                return True
            previous = current
            current = current.next
        return False

    def get_all(self):
        orders = []
        current = self.head
        while current is not None:
            orders.append(current.order)
            current = current.next
        return orders