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

class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self.root.add_child(data)
        return self.root

    def printTree(self, node, level=0):
        if node is not None:
            self.printTree(node.right, level + 1)
            print('     ' * level, node)
            self.printTree(node.left, level + 1)
    def find_node(self, current_node, data):
        if current_node is None:
            return None
        if current_node.data == data:
            return current_node
        elif data < current_node.data:
            return self.find_node(current_node.left, data)
        else:
            return self.find_node(current_node.right, data)
        
    def checkpos(self, data):
        node = self.find_node(self.root, data)
        if self.root.data == data: print("Root")
        elif not node: print("Not exist")
        elif node.left and node.right: print("Inner")
        elif not node.left and not node.right: print("Leaf")
        

T = BST()
inp = [int(i) for i in input('Enter Input : ').split()]
for i in range(1, len(inp)):
    root = T.insert(inp[i])
T.printTree(root)
T.checkpos(inp[0])