""" 

พี่ว่าการสร้าง Tree มันยากเกินไปและใช้เวลานานมาก กว่าต้นไม้จะโต เพราะฉะนั้นเราจะทำอะไรให้มันเร็วกว่าการปลูกต้นไม้ดีกว่า นั่นคือการ เผามันทิ้งไปเลย ยังไงล่ะ

โดยที่เดี๋ยวพี่จะจุดไฟใส่ กิ่ง หรือ ใบไม้สักใบนึง แล้วดูว่าพอเวลาผ่านไปทุกๆนาที จะมีส่วนไหนของต้นไม้บ้างที่ไหม้เกรียมไปแล้วบ้าง 

หลักการทำงานคร่าวๆ 
สร้าง AVL Tree ด้วยความตั้งใจ (ตัวแรกไม่จำเป็นต้องเป็น Root เสมอไป)
จุดไฟที่ node นั้น -> ถือว่า node นั้นไหม้ไปแล้ว
ทุกๆนาที จะมี กิ่ง หรือ ใบ รอบๆข้างที่เชื่อมต่อกับ node นั้นไหม้ทั้งหมด
โดยให้วนดูจาก left child node ของ node นั้นก่อนเสมอ
ตามด้วย right child node 
ปิดท้ายด้วย parent node ของ node นั้น 
ถ้าไม่มี node ที่อยู่ติดกับ node ที่ไหม้ไปแล้ว ก็ปล่อยมันไป
บอกพี่หน่อยว่า แต่ละนาที มี node ไหนที่ไหม้ไปบ้าง
เช่น Testcase #1 : Node ที่จะเผาคือ Node(14)

              14
      12               21
  10     13     15       23
                       22  24

Minute 0 : 14 				(เผาอยู่)
Minute 1 : 12 21 			(ไฟลามไปทาง left child node แล้วค่อยไป right child node)
Minute 2 : 10 13 15 23 	(ไฟลามเหมือนเดิม วนไป)
Minute 3 : 22 24 			(Node(10), Node(13) ไม่มีตัวต่อแล้ว ก็ไม่ต้องสนอะไร ไฟลามไป child ของ node ที่เหลือแทน)




Testcase : #1
Enter node and burn node : 12 14 21 22 13 15 10 23 24/14
              14               
      12               21       
  10       13       15       23   
                        22   24 
14
12 21 
10 13 15 23 
22 24 

Testcase : #2
Enter node and burn node : 2 234 16 643/-234
      16       
  2       234   
            643 
There is no -234 in the tree.

Testcase : #3
Enter node and burn node : 1 2 3 4 5 6 7 8 9 0 10 11/0
              4               
      2               8       
  1       3       6       10   
                5   7   9   11 
0
1
2
3 4
8 
6 10 
5 7 9 11 

Testcase : #4
Enter node and burn node : -4 34 12 845 2 13 834 23 12 4 76 32 45 68/68
                              13                               
              12                               34               
      2               12               23               834       
  -4       4                               32       68       845   
                                                45   76         
68
45 76 834
845 34
23 13
32 12 
2 12 
-4 4 

Testcase : #5
Enter node and burn node : 6 5 3 21 45 687 87 3 2 1 234 54 24 78 34 0 342 1923 2468/87
                              21                               
              3                               87               
      1               5               45               342       
          2       3       6       24       54       234       1923   
                                    34       78           687   2468 
87
45 342 21
24 54 234 1923 3 
34 78 687 2468 1 5 
0 2 3 6 


"""
class Queue:
    def __init__(self, list=None):
        if list == None:
            self.items = []
        else:
            self.items = list
        
    def enQueue(self, i):
        self.items.append(i)

    def deQueue(self):
        if not self.isEmpty():
            return self.items.pop(0)
        return -1
    
    def isEmpty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)


class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None
        self.height = 1

class AVLTree:
    def getHeight(self, node):
        if not node:
            return 0
        return node.height

    def getBalance(self, node):
        if not node:
            return 0
        return self.getHeight(node.left) - self.getHeight(node.right)

    def leftRotate(self, z):
        y = z.right
        T2 = y.left

        y.left = z
        z.right = T2

        z.height = 1 + max(self.getHeight(z.left), self.getHeight(z.right))
        y.height = 1 + max(self.getHeight(y.left), self.getHeight(y.right))

        return y

    def rightRotate(self, z):
        y = z.left
        T3 = y.right

        y.right = z
        z.left = T3

        z.height = 1 + max(self.getHeight(z.left), self.getHeight(z.right))
        y.height = 1 + max(self.getHeight(y.left), self.getHeight(y.right))

        return y

    def insert(self, node, key):
        if not node:
            return AVLNode(key)
        elif key < node.key:
            node.left = self.insert(node.left, key)
            node.left.parent = node
        else:
            node.right = self.insert(node.right, key)
            node.right.parent = node

        node.height = 1 + max(self.getHeight(node.left), self.getHeight(node.right))

        balance = self.getBalance(node)

        if balance > 1 and key < node.left.key:
            return self.rightRotate(node)

        if balance < -1 and key > node.right.key:
            return self.leftRotate(node)

        if balance > 1 and key > node.left.key:
            node.left = self.leftRotate(node.left)
            return self.rightRotate(node)

        if balance < -1 and key < node.right.key:
            node.right = self.rightRotate(node.right)
            return self.leftRotate(node)

        return node

    def printTree(self, node):
        if not node:
            return

        height = self.getHeight(node)
        width = (1 << height) - 1
        result = [[" " for _ in range(width)] for _ in range(height)]

        def fill(node, level, left, right):
            if not node:
                return
            mid = (left + right) // 2
            result[level][mid] = str(node.key)
            fill(node.left, level + 1, left, mid - 1)
            fill(node.right, level + 1, mid + 1, right)

        fill(node, 0, 0, width - 1)

        for row in result:
            print(" ".join(row))

    def burnTree(self, root, start_key):
        from collections import deque

        def findNode(node, key):
            if not node:
                return None
            if node.key == key:
                return node
            left = findNode(node.left, key)
            if left:
                return left
            return findNode(node.right, key)

        start_node = findNode(root, start_key)
        if not start_node:
            print(f"There is no {start_key} in the tree.")
            return

        burned = set()
        queue = deque([start_node])
        minutes = 0

        while queue:
            current_level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                if node not in burned:
                    burned.add(node)
                    current_level.append(node.key)
                    if node.left and node.left not in burned:
                        queue.append(node.left)
                    if node.right and node.right not in burned:
                        queue.append(node.right)
                    if node.parent and node.parent not in burned:
                        queue.append(node.parent)

            if current_level:
                # print(f"Minute {minutes}: {' '.join(map(str, current_level))}")
                print(f"{' '.join(map(str, current_level))}")
                minutes += 1

avl_tree = AVLTree()
root = None

seq = input("Enter node and burn node : ")
nodes = map(int, seq.split("/")[0].split())
burn_node_start = int(seq.split("/")[-1].split()[0])
for node in nodes:
    root = avl_tree.insert(root, node)

avl_tree.printTree(root)
avl_tree.burnTree(root, burn_node_start)