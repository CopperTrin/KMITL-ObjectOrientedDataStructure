class Tree:
    class Node:
        def __init__(self, data, left=None, right=None):
            self.data = data
            self.left = left
            self.right = right

        def __str__(self):
            return str(self.data)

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
            return self.Node(data)
        if data < root.data:
            root.left = self._add(root.left, data)
        else:
            root.right = self._add(root.right, data)
        return root

    def _printTree(self, node, level=0):
        if node is not None:
            self._printTree(node.right, level + 1)
            if node.data is not None:
                print('     ' * level, node.data)
            self._printTree(node.left, level + 1)

    def find_node(self, data):
        if self.root:
            return self.root.find_node(data)
        return None

    def postOrder_attack(self, cond):
        self.root = self._postOrder_attack(self.root, cond, ap=0, path=[])

    def _postOrder_attack(self, root, cond, ap, path):
        if root is None:
            return None

        path = path + [root.data]
        ap += root.data

        root.left = self._postOrder_attack(root.left, cond, ap, path)
        root.right = self._postOrder_attack(root.right, cond, ap, path)

        if not root.left and not root.right:
            global count_delete
            if cond[0] == 'L' and ap < cond[1]:
                print(f'{count_delete}) {"->".join([str(i) for i in path])} = {ap}')
                return None
            if cond[0] == 'EQ' and ap == cond[1]:
                print(f'{count_delete}) {"->".join([str(i) for i in path])} = {ap}')
                return None
            if cond[0] == 'M' and ap > cond[1]:
                print(f'{count_delete}) {"->".join([str(i) for i in path])} = {ap}')
                return None

        return root

T = Tree()
city_tree = [100, 70, 200, 34, 80, 300]
b_condition = [['L', 250], ['EQ', 250], ['M', 250]]

for i in city_tree:
    T.add(i)
T._printTree(T.root)
print("-" * 20)
for condition in b_condition:
    print("--------------------------------------------------")
    count_delete = 0
    if condition[0] == 'M': print(f"Removing paths where the sum is greater than {condition[1]}")
    elif condition[0] == 'L': print(f"Removing paths where the sum is less than {condition[1]}")
    elif condition[0] == 'EQ': print(f"Removing paths where the sum is equal than {condition[1]}")
    T.postOrder_attack(condition)
    print("--------------------------------------------------")
    T._printTree(T.root)