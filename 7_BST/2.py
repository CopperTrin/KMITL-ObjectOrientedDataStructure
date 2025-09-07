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

    def in_order_traversal(self):
        elements = []
        if self.left:
            elements += self.left.in_order_traversal()

        elements.append(self.data)

        if self.right:
            elements += self.right.in_order_traversal()

        return elements
        
    
    def pre_order_traversal(self):
        elements = []

        elements.append(self.data)
        if self.left:
            elements += self.left.pre_order_traversal()

        if self.right:
            elements += self.right.pre_order_traversal()

        return elements
    
    def post_order_traversal(self):
        elements = []

        if self.left:
            elements += self.left.post_order_traversal()

        if self.right:
            elements += self.right.post_order_traversal()

        elements.append(self.data)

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
    
    def in_order_traversal(self):
        return self.root.in_order_traversal()
    
    def pre_order_traversal(self):
        return self.root.pre_order_traversal()
    
    def post_order_traversal(self):
        return self.root.post_order_traversal()
    
    def breadth(self):
        q =Queue([self.root])
        result = []
        while not q.isEmpty():
            n = q.deQueue()
            result.append(n.data)
            if n.left: q.enQueue(n.left)
            if n.right: q.enQueue(n.right)
        return result

    def printTree(self, node, level=0):
        if node is not None:
            self.printTree(node.right, level + 1)
            print('     ' * level, node)
            self.printTree(node.left, level + 1)

    def search_below(self, value):
        result = []
        for i in self.root.pre_order_traversal():
            if value > i: result.append(i)
        if result == []: return "Not have"
        result.sort()
        result = [str(i) for i in result]
        return " ".join(result)

T = BST()
inp = input('Enter Input : ').split("|")
inp[0] = [int(i) for i in inp[0].split()]
for i in inp[0]:
    root = T.insert(i)
T.printTree(root)
print("--------------------------------------------------")
print(f"Below {inp[1]} : {T.search_below(int(inp[1]))}")
