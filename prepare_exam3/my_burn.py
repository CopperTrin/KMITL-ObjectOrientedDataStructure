class Queue:
    def __init__(self, list = None):
        if list == None:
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
    
    def __str__(self):
        if self.isEmpty():
            return "Empty"
        return ', '.join(self.items)

class AVLTree:
    class AVLNode:
        def __init__(self,data,left = None,right = None,parent = None):
            self.data = data
            self.left = left
            self.right = right
            self.parent = parent
            self.height = 1
        
        def __str__(self):
            return str(self.data)
        
        def setHeight(self):
            self.height = 1 + max(self.getHeight(self.left), self.getHeight(self.right))

        def getHeight(self,node):
            return 0 if node is None else node.height
        
        def balanceValue(self):
            return self.getHeight(self.left) - self.getHeight(self.right)
        
        def find_node(self, data):
            if self is None:
                return None
            if self.data == data:
                return self
            elif data < self.data:
                return self.left.find_node(data) if self.left else None
            else:
                return self.right.find_node(data) if self.right else None
        
    def __init__(self):
        self.root = None

    def rotateLeftChild(self, z):
        y = z.right
        x = y.left
        y.left = z
        z.right = x
        z.setHeight()
        y.setHeight()
        return y
    
    def rotateRightChild(self, z):
        y = z.left
        x = y.right
        y.right = z
        z.left = x
        z.setHeight()
        y.setHeight()
        return y

    def add(self,data):
        self.root = self._add(self.root, data)
    
    def _add(self,root,data):
        if root is None: return self.AVLNode(data)
        if data < root.data:
            root.left = self._add(root.left,data)
            root.left.parent = root
        else:
            root.right = self._add(root.right, data)
            root.right.parent = root

        root.setHeight()
        balance = root.balanceValue()
        if balance > 1:
            if data> root.left.data:
                root.left = self.rotateLeftChild(root.left)
            root = self.rotateRightChild(root)
        elif balance < -1:
            if data < root.right.data:
                root.right = self.rotateRightChild(root.right)
            root = self.rotateLeftChild(root)

        return root
    
    def _printTree(self, node, level=0):
        if node is not None:
            self._printTree(node.right, level + 1)
            print('     ' * level, node.data)
            self._printTree(node.left, level + 1)

    def find_node(self, data):
        if self.root:
            return self.root.find_node(data)
        return None

    def burn_node(self, node):
        burned = []
        q = Queue([node])
        while not q.isEmpty():
            burn_this_min = []
            for i in range(q.size()):
                node = q.deQueue()
                if node not in burned:
                    burned.append(node)
                    burn_this_min.append(node.data)
                    if node.left and node.left not in burned:
                        q.enQueue(node.left)
                    if node.right and node.right not in burned:
                        q.enQueue(node.right)
                    if node.parent and node.parent not in burned:
                        q.enQueue(node.parent)
            print(burn_this_min)
                    
                    




T = AVLTree()
num = [1,2,3,4,5,6,7]

for i in num:
    T.add(i)
start_node = T.find_node(4)
T.burn_node(start_node)
T._printTree(T.root)