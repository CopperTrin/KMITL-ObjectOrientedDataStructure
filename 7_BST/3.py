class Queue:
    def __init__(self, list=None):
        if list is None:
            self.items = []
        else:
            self.items = list

    def enQueue(self, i):
        self.items.append(i)

    def deQueue(self):
        return self.items.pop(0)
    
    def isEmpty(self):
        return self.items == []

    def size(self):
        return len(self.items)

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
    
    def __str__(self):
        return str(self.data)
    
    def add_child(self, data):
        if data == self.data:
            return 

        if data < self.data:
            if self.left:
                self.left.add_child(data)
            else:
                self.left = Node(data)
        else:
            if self.right:
                self.right.add_child(data)
            else:
                self.right = Node(data)

    def pre_order_traversal(self):
        elements = []

        elements.append(self.data)
        if self.left:
            elements += self.left.pre_order_traversal()

        if self.right:
            elements += self.right.pre_order_traversal()

        return elements

class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self.root.add_child(data)
        return self.root


    def find_node(self, current_node, data):
        if current_node is None:
            return None
        if current_node.data == data:
            return current_node
        elif data < current_node.data:
            return self.find_node(current_node.left, data)
        else:
            return self.find_node(current_node.right, data)
    
    def get_all_children(self, data):
        node = self.find_node(self.root,data)
        if node is None:
            return []
        return node.pre_order_traversal()
    
    

T = BST()
inp = input('Enter the BST values and search value: ').split(",")
values = [int(i) for i in inp[0].split()]
search_value = int(inp[1].strip())

for value in values:
    T.insert(value)

output = T.get_all_children(search_value)
print(f"Input: root = {values}, val = {search_value}")
print(f"Output: {output}")
