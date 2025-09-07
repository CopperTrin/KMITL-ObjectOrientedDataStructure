class AVLTree:

    class AVLNode:

        def __init__(self, data, left=None, right=None):
            self.data = data
            self.left = left
            self.right = right
            self.height = 1  

        def __str__(self):
            return str(self.data)

        def setHeight(self):
            self.height = 1 + max(self.getHeight(self.left), self.getHeight(self.right))

        def getHeight(self, node):
            return 0 if node is None else node.height

        def balanceValue(self):
            return self.getHeight(self.left) - self.getHeight(self.right)

    def __init__(self):
        self.root = None

    def add(self, data):
        self.root = self._add(self.root, data)

    def _add(self, root, data):
        if root is None:
            return self.AVLNode(data)
        if data < root.data:
            root.left = self._add(root.left, data)
        else:
            root.right = self._add(root.right, data)

        root.setHeight()
        balance = root.balanceValue()
        
        if balance > 1: 
            if data > root.left.data: 
                print("Right Left Rotation")
                root.left = self.rotateLeftChild(root.left)
                root = self.rotateRightChild(root) 
            else: 
                print("Right Right Rotation")
                root = self.rotateRightChild(root)  
        elif balance < -1: 
            if data < root.right.data: 
                print("Left Right Rotation")
                root.right = self.rotateRightChild(root.right)
                root = self.rotateLeftChild(root)  
            else:
                
                print("Left Left Rotation")
                root = self.rotateLeftChild(root)  

        return root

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

    def postOrder(self):
        print("AVLTree post-order : ", end="")
        self._postOrder(self.root)
        print()

    def _postOrder(self, root):
        if root:
            self._postOrder(root.left)
            self._postOrder(root.right)
            print(root.data, end=" ")

    def printTree(self):
        self._printTree(self.root)

    def _printTree(self, node, level=0):
        if node != None:
            self._printTree(node.right, level + 1)
            print('     ' * level, node)
            self._printTree(node.left, level + 1)


# Test cases
avl1 = AVLTree()
print(" *** AVL Tree Insert Element ***") 
data = input("Enter Input : ").split()
for e in data:
    print("insert :",e)
    avl1.add(int(e))
    avl1.printTree()
    print("====================")