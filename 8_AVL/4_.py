class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.height = 1

    def __repr__(self):
        return f"Node({self.data})"

class AVLTree:
    def __init__(self):
        self.root = None

    def height(self, node):
        if not node:
            return 0
        return node.height

    def balance(self, node):
        if not node:
            return 0
        return self.height(node.left) - self.height(node.right)

    def update_height(self, node):
        if not node:
            return 0
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    def right_rotate(self, y):
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        self.update_height(y)
        self.update_height(x)
        return x

    def left_rotate(self, x):
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        self.update_height(x)
        self.update_height(y)
        return y

    def insert(self, root, key):
        if not root:
            return Node(key)
        elif key < root.data:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)

        self.update_height(root)
        balance = self.balance(root)

        if balance > 1: 
            if key < root.left.data:  # Left-Left case
                return self.right_rotate(root)
            else:  # Left-Right case
                root.left = self.left_rotate(root.left)
                return self.right_rotate(root)
        elif balance < -1: 
            if key > root.right.data:  # Right-Right case
                return self.left_rotate(root)
            else:  # Right-Left case
                root.right = self.right_rotate(root.right)
                return self.left_rotate(root)

        return root

    def insert_key(self, key):
        self.root = self.insert(self.root, key)

    def in_order_traversal(self, node):
        nodes = []
        if node:
            nodes.extend(self.in_order_traversal(node.left))
            nodes.append(node)
            nodes.extend(self.in_order_traversal(node.right))
        return nodes

    def find_node(self, value):
        if not self.root:
            return None
        traversed_nodes = []
        current_node = self.root
        while current_node:
            traversed_nodes.append(current_node)
            if value == current_node.data:
                return traversed_nodes
            if value > current_node.data:
                current_node = current_node.right
            else:
                current_node = current_node.left
        return None

    def _gen_display(self, node):
        if not node:
            return [], 0, 0, 0
        lt, lf, lv, lb = self._gen_display(node.left)
        rt, rf, rv, rb = self._gen_display(node.right)
        data = str(node.data)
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

good_tree = AVLTree()
straighten_at, straighten_direction, datas = input('Enter input: ').split(',')
for insert_data in map(int, datas.split()):
    good_tree.insert_key(insert_data)

print("Before")
good_image = good_tree._gen_display(good_tree.root)
print('\n'.join(good_image[0]))
print("-" * sum(good_image[1:]))

bad_tree = AVLTree()
bad_tree.root = good_tree.root

straighten_at = int(straighten_at)
straighten_from_node = bad_tree.find_node(straighten_at)
if straighten_from_node:
    inorder_nodes = bad_tree.in_order_traversal(straighten_from_node[-1])
    inorder_datas = [i.data for i in inorder_nodes]

    if straighten_direction == 'right':
        inorder_datas = inorder_datas[::-1]
    straightened_node_root = Node(inorder_datas.pop())
    current_node = straightened_node_root
    while inorder_datas:
        data = inorder_datas.pop()
        if straighten_direction == 'right':
            current_node.right = Node(data)
            current_node = current_node.right
        else:
            current_node.left = Node(data)
            current_node = current_node.left

    if bad_tree.root and straighten_from_node[-1].data == bad_tree.root.data:
        bad_tree.root = straightened_node_root
    elif straighten_at >= straighten_from_node[-2].data:
        straighten_from_node[-2].right = straightened_node_root
    elif straighten_at < straighten_from_node[-2].data:
        straighten_from_node[-2].left = straightened_node_root

    print("After")
    bad_image = bad_tree._gen_display(bad_tree.root)
    print('\n'.join(bad_image[0]))
else:
    print(f'No {straighten_at} in this tree')