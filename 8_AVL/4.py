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

        def _gen_display(self) -> 'tuple[list, int, int, int]':
            if self is None:
                return [], 0, 0, 0
            lt, lf, lv, lb = (self.left._gen_display() if self.left else ([], 0, 0, 0))
            rt, rf, rv, rb = (self.right._gen_display() if self.right else ([], 0, 0, 0))
            data = str(self.data)
            if not lt and not rt:
                return [data], 0, len(data), 0
            add_left, add_right = int(bool(lt)), int(bool(rt))
            line = ((' '*(lf+lv) + '/' + ' '*(lb)) * add_left +
                    ' ' * len(data) +
                    (' '*rf + '\\' + ' '*(rv+rb)) * add_right)
            out = [' '*(lf+lv+add_left) + '_'*lb + data +
                   '_'*rf + ' '*(rv+rb+add_right), line]
            if len(lt) > len(rt):
                rt.extend([' ' * (rf+rv+rb)] * (len(lt) - len(rt)))
            elif len(lt) < len(rt):
                lt.extend([' ' * (lf+lv+lb)] * (len(rt) - len(lt)))
            for l, r in zip(lt, rt):
                out.append(l + ' '*(len(data)+add_left+add_right) + r)
            return out, (lf+lv+lb+add_left), len(data), (rf+rv+rb+add_right)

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
            if data < root.left.data:  # Left-Left case
                return self.rotateRightChild(root)
            else:  # Left-Right case
                root.left = self.rotateLeftChild(root.left)
                return self.rotateRightChild(root)
        elif balance < -1: 
            if data > root.right.data:  # Right-Right case
                return self.rotateLeftChild(root)
            else:  # Right-Left case
                root.right = self.rotateRightChild(root.right)
                return self.rotateLeftChild(root)

        return root

    def rotateLeftChild(self, z):
        if z.right == None:
            return z
        y = z.right
        x = y.left

        y.left = z
        z.right = x

        z.setHeight()
        y.setHeight()

        return y

    def rotateRightChild(self, z):
        if z.left == None:
            return z
        y = z.left
        x = y.right

        y.right = z
        z.left = x

        z.setHeight()
        y.setHeight()

        return y

    def printTree(self):
        if self.root:
            lines, *_ = self.root._gen_display()
            for line in lines:
                print(line)
            print("-" * len(lines[0]))
        else:
            print("Tree is empty.")
    
    def find_node(self, data):
        if self.root:
            return self.root.find_node(data)
        return None

    def rotate_until_straight(self, root ,direction, target):
        if target.data < root.data:
            root.left = self.rotate_until_straight(root.left, direction, target)
        elif target.data > root.data:
            root.right = self.rotate_until_straight(root.right, direction, target)
        else:
            
            if direction == 'left':
                if root.right != None: 
                    root.right = self.rotate_until_straight(root.right,direction, root.right)
                    while root.right != None: root = self.rotateLeftChild(root)
                if root.left != None:
                    root.left = self.rotate_until_straight(root.left,direction, root.left)

            if direction == 'right':
                if root.left != None:
                    root.left = self.rotate_until_straight(root.left,direction, root.left)
                    while root.left != None: root = self.rotateLeftChild(root)
                if root.right != None:
                    root.right = self.rotate_until_straight(root.right,direction, root.right)
        
        return root

        

# Test cases
avl1 = AVLTree()
input_data = input("Enter input: ")
# input_data = ("4,left,1 2 3 4 5")
rotate, direction, nums = input_data.split(',')
rotate = int(rotate)
nums = nums.split()

for e in nums:
    avl1.add(int(e))

# Visualization
print("Before")
avl1.printTree()


print("After")
if avl1.find_node(rotate):
    rotate_node = avl1.find_node(rotate)
    avl1.root = (avl1.rotate_until_straight(avl1.root, direction , rotate_node))
else: print(f"No {rotate} in this tree")


avl1.printTree()