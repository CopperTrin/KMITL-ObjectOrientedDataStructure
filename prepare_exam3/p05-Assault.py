"""
เมือง A มีการวางผังเมืองคล้ายกับ Binary Search Tree โดยมีเมืองหลวง/ศูนย์กลางคือ root และหัวเมืองอื่นๆคือ node ต่างๆที่ขึ้นตรงกันเป็นทอดๆไปยัง

ศูนย์กลาง ในข้อนี้นักศึกษาจะได้รับบทเป็นขุนพลแห่งเมือง B เพื่อนำทัพไปบุกเมือง A โดยจะต้องโจมตีตั้งแต่หัวเมืองที่อยู่นอกสุด(เริ่มจากซ้าย-ไป-ขวา) ไปถึงยังศูนย์กลาง และหากเมืองหลวง A ถูกทำลายได้จะถือว่าขุนพลแห่งเมือง B นำทัพชนะในครั้งนี้ได้


เมือง A:

รับตัวเลขจาก input เพื่อสร้างกำลังในหัวเมืองต่างๆ ซึ่งจะถือว่าตัวเลขที่รับเข้ามาจะเเทน nodeๆ นึง (ตัวเลขตัวแรกจะถือเป็นกำลังของเมืองหลวง), (กำลังพลจะเป็นตัวเลขจำนวนเต็มเท่านั้น)

ตัวเลขแต่ละตัวใน BST จะเเทนกำลังทั้งหมดที่เมืองนั้นๆมีต่อมาในตามลำดับ

เมื่อแต่ละหัวเมืองจะถูกโจมตี พระราชาแห่งเมือง A ได้สั่งให้กำลังทั้งหมดของแต่ละเมืองที่มีเส้นทางไปถึงยังหัวเมืองนั้นๆ ไปรวมกำลังเพื่อช่วยป้องกันหัวเมืองนั้นๆไว้

หน้าที่ของขุนพลเมือง B:

รับ input เพื่อที่จะกำนดกำลังพลฝ่ายของตน ซึ่งเนื่องจากพลเมืองที่ร่วมรบนั้นมีจำนวนที่จำกัด ทำให้ขุนพลต้องแบ่งพลเมืองในการต่อสู่ศึกครั้งนี้ อีกทั้งยังไม่สามารถตีเมืองทั้งหมดได้ในรอบเดียว จึงต้องแบ่งเป็นรอบๆในการตีอีกด้วย โดยในการตีแต่ละรอบจะถูกกำหนดตามเงื่อนไขที่ขุนพลสั่ง โดยเงื่อนไขที่ขุนพลสั่งได้จะมีดังนี้ (k = จำนวนพลเมืองที่ต้องมี), (กำลังพลจะเป็นตัวเลขจำนวนเต็มเท่านั้น)

1. รวมกำลังพลเมือง ให้มากกว่า k และไปร่วมรบ : M

2. รวมกำลังพลเมือง ให้น้อยกว่า k และไปร่วมรบ : L

3. รวมกำลังพลเมือง ให้เท่ากับ k และไปร่วมรบ : EQ

โดยที่ขุนพลไม่สนใจว่ากำลังในแต่หัวเมือง A นั้นมีเท่าไหร่ คิดแค่ว่าส่งไปเป็นเงื่อนไขแบบนี้คงจะชนะ


การทำลายแต่ละหัวเมือง A:

หากหัวเมืองที่จะถูกโจมตีรวมกำลังแล้ว ยังแพ้ให้กับเงื่อนไขกองทัพของทัพ B จะถือว่าเมืองนั้นถูกทำลาย และจะต้องแสดงเส้นทางของกำลังพล และผลลัพธ์รวมของหัวเมืองที่ถูกทำลายนั้นทาง output ด้วย และเมื่อตีเมืองใดเมืองนึงสำเร็จจะกองทัพกองนั้นจะรุกตีเมืองอื่นต่อทันที จนกว่าจะเจอเมืองที่กองทัพนั้นสู้ไม่ไหวตามเงื่อนไขที่กำหนดมา

หากทัพ B ตีไม่ชนะ(ไม่ตรงกับเงื่อนไขของขุนพล B) จะถือว่าตีเมืองนั้นไม่สำเร็จ และจะไม่แสดงอะไรออกมาที่ output

หากทัพโค่นเมืองหลวง A ได้จะแสดงประโยคว่า “City A has fallen!” และจะจบการรบทันที แม้ว่าขุนพลจะส่งกองทัพมาเพิ่มก็ตาม


ตัวอย่าง

Input :

Enter <Create City A (BST)>/<Create conditions and deploy the army>:

100 70 200 34 80 300/L 250,EQ 250,M 250

อธิบาย input:

100 70 200 34 80 300 : นำเลขเหล่านี้ไปสร้างเป็นเมือง A ตามหลักของ Binary Search Tree (100 = root)

L 250,EQ 250,M 250 : การกำหนดเงื่อนไข(L, EQ, M) พร้อมกับกำลังพลของทัพ B(250, 250, 250 ตามลำดับ)

		

Output :

(City A) Before the war:

       		300

  	200

 100

       		80

  	70

       		34

>> ผลลัพธ์จากการสร้างเมือง A ตามหลัก Binary Search Tree

--------------------------------------------------

Removing paths where the sum is less than 250:

1) 100->70->34 = 204

--------------------------------------------------

(City A) After the war:

       		300

  	200

 100

       		80

  	70

>> ผลลัพธ์จากตีเมือง A ด้วยกำลังพลน้อยกว่า 250 ทำให้เมือง 34 ที่มีกำลังผลรวมได้ 204 แตกไปในที่สุด

--------------------------------------------------

Removing paths where the sum is equal to 250:

1) 100->70->80 = 250

--------------------------------------------------

(City A) After the war:

       		300

  	200

 100

  	70

>> ผลลัพธ์จากตีเมือง A ด้วยกำลังพลเท่ากับ 250 ทำให้เมือง 80 ที่มีกำลังผลรวมได้ 250 แตกไปในที่สุด

--------------------------------------------------

Removing paths where the sum is greater than 250:

1) 100->200->300 = 600

2) 100->200 = 300

--------------------------------------------------

(City A) After the war:

 100

  	70

>> ผลลัพธ์จากตีเมือง A ด้วยกำลังพลมากกว่า 250 ทำให้เมือง 300 และ 200 ที่มีกำลังผลรวมได้ 600 และ 300 ตามลำดับแตกไปในที่สุด

Enter <Create City A (BST)>/<Create conditions and deploy the army>: 100 70 200 34 80 300/L 250,EQ 250,M 250
(City A) Before the war:
           300
      200
 100
           80
      70
           34
--------------------------------------------------
Removing paths where the sum is less than 250:
1) 100->70->34 = 204
--------------------------------------------------
(City A) After the war:
           300
      200
 100
           80
      70
--------------------------------------------------
Removing paths where the sum is equal to 250:
1) 100->70->80 = 250
--------------------------------------------------
(City A) After the war:
           300
      200
 100
      70
--------------------------------------------------
Removing paths where the sum is greater than 250:
1) 100->200->300 = 600
2) 100->200 = 300
--------------------------------------------------
(City A) After the war:
 100
      70
      
Enter <Create City A (BST)>/<Create conditions and deploy the army>: 1 6 8 7 8 0 2 3 10/L 5,M 5
(City A) Before the war:
                     10
                8
           8
                7
      6
                3
           2
 1
      0
--------------------------------------------------
Removing paths where the sum is less than 5:
1) 1->0 = 1
--------------------------------------------------
(City A) After the war:
                     10
                8
           8
                7
      6
                3
           2
 1
--------------------------------------------------
Removing paths where the sum is greater than 5:
1) 1->6->2->3 = 12
2) 1->6->2 = 9
3) 1->6->8->7 = 22
4) 1->6->8->8->10 = 33
5) 1->6->8->8 = 23
6) 1->6->8 = 15
7) 1->6 = 7
--------------------------------------------------
(City A) After the war:
 1
 
 Enter <Create City A (BST)>/<Create conditions and deploy the army>: 555 222 888 777 444 000 555/L 789879
(City A) Before the war:
      888
           777
                555
 555
           444
      222
           0
--------------------------------------------------
Removing paths where the sum is less than 789879:
1) 555->222->0 = 777
2) 555->222->444 = 1221
3) 555->222 = 777
4) 555->888->777->555 = 2775
5) 555->888->777 = 2220
6) 555->888 = 1443
7) 555 = 555
--------------------------------------------------
(City A) After the war:
City A has fallen!

Enter <Create City A (BST)>/<Create conditions and deploy the army>: 0 -1 0 -2 -30 -8 -99 -7 -6/L -40,M -99,EQ 100
(City A) Before the war:
      0
 0
      -1
           -2
                               -6
                          -7
                     -8
                -30
                     -99
--------------------------------------------------
Removing paths where the sum is less than -40:
1) 0->-1->-2->-30->-99 = -132
2) 0->-1->-2->-30->-8->-7->-6 = -54
3) 0->-1->-2->-30->-8->-7 = -48
4) 0->-1->-2->-30->-8 = -41
--------------------------------------------------
(City A) After the war:
      0
 0
      -1
           -2
                -30
--------------------------------------------------
Removing paths where the sum is greater than -99:
1) 0->-1->-2->-30 = -33
2) 0->-1->-2 = -3
3) 0->-1 = -1
4) 0->0 = 0
5) 0 = 0
--------------------------------------------------
(City A) After the war:
City A has fallen!

Enter <Create City A (BST)>/<Create conditions and deploy the army>: 9 8 7 6 7 8 9/L 30,M 30,EQ 30
(City A) Before the war:
      9
 9
           8
      8
                7
           7
                6
--------------------------------------------------
Removing paths where the sum is less than 30:
1) 9->8->8 = 25
2) 9->9 = 18
--------------------------------------------------
(City A) After the war:
 9
      8
                7
           7
                6
--------------------------------------------------
Removing paths where the sum is greater than 30:
1) 9->8->7->7 = 31
--------------------------------------------------
(City A) After the war:
 9
      8
           7
                6
--------------------------------------------------
Removing paths where the sum is equal to 30:
1) 9->8->7->6 = 30
--------------------------------------------------
(City A) After the war:
 9
      8
           7
           
Enter <Create City A (BST)>/<Create conditions and deploy the army>: 1 2 3/EQ 6,EQ 5,EQ 4,EQ 3
(City A) Before the war:
           3
      2
 1
--------------------------------------------------
Removing paths where the sum is equal to 6:
1) 1->2->3 = 6
--------------------------------------------------
(City A) After the war:
      2
 1
--------------------------------------------------
Removing paths where the sum is equal to 5:
No paths were removed.
--------------------------------------------------
(City A) After the war:
      2
 1
--------------------------------------------------
Removing paths where the sum is equal to 4:
No paths were removed.
--------------------------------------------------
(City A) After the war:
      2
 1
--------------------------------------------------
Removing paths where the sum is equal to 3:
1) 1->2 = 3
--------------------------------------------------
(City A) After the war:
 1
 
 Enter <Create City A (BST)>/<Create conditions and deploy the army>: 1 1 1 1 1 1 1/M 1,L 1,EQ 1
(City A) Before the war:
                               1
                          1
                     1
                1
           1
      1
 1
--------------------------------------------------
Removing paths where the sum is greater than 1:
1) 1->1->1->1->1->1->1 = 7
2) 1->1->1->1->1->1 = 6
3) 1->1->1->1->1 = 5
4) 1->1->1->1 = 4
5) 1->1->1 = 3
6) 1->1 = 2
--------------------------------------------------
(City A) After the war:
 1
--------------------------------------------------
Removing paths where the sum is less than 1:
No paths were removed.
--------------------------------------------------
(City A) After the war:
 1
--------------------------------------------------
Removing paths where the sum is equal to 1:
1) 1 = 1
--------------------------------------------------
(City A) After the war:
City A has fallen!

"""

class Queue:
    def __init__(self, items=None):
        if items is None:
            self.queue = []
        else:
            self.queue = items
    
    def enqueue(self, data):
        self.queue.append(data)
        
    def dequeue(self):
        return self.queue.pop(0)
    
    def isEmpty(self):
        return self.queue == []

class Node:
    def __init__(self, data): 
        self.data = data  
        self.left = None  
        self.right = None 
        self.level = None 

    def __str__(self):
        return str(self.data)
    
class BinarySearchTree:
    def __init__(self): 
        self.root = None
        
    def create(self, val):
        if self.root is None:
            self.root = Node(val)
        else:
            current = self.root
            while True:
                if val < current.data:
                    if current.left:
                        current = current.left
                    else:
                        current.left = Node(val)
                        break
                elif val >= current.data:
                    if current.right:
                        current = current.right
                    else:
                        current.right = Node(val)
                        break
                else:
                    break
                
    def deleteTheLeaf(self, key):
        self.root = self._deleteTheLeaf(self.root, key)

    def _deleteTheLeaf(self, root, key):
        if root is None:
            return root

        if key < root.data:
            root.left = self._deleteTheLeaf(root.left, key)
        elif key > root.data:
            root.right = self._deleteTheLeaf(root.right, key)
        else:
            if root.left is None and root.right is None:
                return None
            elif root.right is not None:
                root.right = self._deleteTheLeaf(root.right, key)
            else:
                # print(f"Node {root.data} is not a leaf and cannot be deleted.")
                return root

        return root
    
    def findLeafPath(self, key):
        return self._findLeafPath(self.root, key, [])

    def _findLeafPath(self, root, key, path, val_sum=0):
        if root is None:
            return [], 0
        
        # Add the current node's data to the path
        path.append(root.data)
        val_sum += root.data
        
        # If the node is a leaf and matches the key
        if root.data == key and root.left is None and root.right is None:
            return path, val_sum
        
        # If the key is less than the current node's data, go left
        if key < root.data:
            return self._findLeafPath(root.left, key, path, val_sum)
        
        # Otherwise, go right
        return self._findLeafPath(root.right, key, path, val_sum)
        
    def levelOrder(self):
        level_lst = []
        q = Queue()
        q.enqueue(self.root)
        while not q.isEmpty():
            node = q.dequeue()
            level_lst.append(node.data)
            if node.left is not None:
                q.enqueue(node.left)
            if node.right is not None:
                q.enqueue(node.right)
        return level_lst
    
    def postOrder(self):
        return self._postOrder(self.root, [])
    
    def _postOrder(self, root, result):
        if root:
            self._postOrder(root.left, result)
            self._postOrder(root.right, result)
            result.append(root.data)
        return result
                
def printTree90(node, level=0):
    if node is not None:
        printTree90(node.right, level + 1)
        print('     ' * level, node)
        printTree90(node.left, level + 1)
        
def assaultCityA(tree, op_lst):
    print("(City A) Before the war:")
    printTree90(tree.root)
    for index, operation in enumerate(op_lst):
        op = operation.split()
        army_lst = tree.postOrder()
        path_lst = []
        
        print('-'*50)
        # print(f"*** army_lst: {army_lst}")
        
        if op[0] == 'L':
            print(f"Removing paths where the sum is less than {int(op[1])}:")
            for army in army_lst:
                path, val_sum = tree.findLeafPath(army)
                # print(f"army: {army}, path: {path}, val_sum: {val_sum}")
                if val_sum < int(op[1]):
                    if path != []:
                        path_lst.append(path)
                    # path_lst.append(path)
                    tree.deleteTheLeaf(army)

        elif op[0] == 'M':
            print(f"Removing paths where the sum is greater than {int(op[1])}:")
            for army in army_lst:
                path, val_sum = tree.findLeafPath(army)
                # print(f"army: {army}, path: {path}, val_sum: {val_sum}")
                if val_sum > int(op[1]):
                    if path != []:
                        path_lst.append(path)
                    tree.deleteTheLeaf(army)
                    
        elif op[0] == 'EQ':
            print(f"Removing paths where the sum is equal to {int(op[1])}:")
            for army in army_lst:
                path, val_sum = tree.findLeafPath(army)
                # print(f"army: {army}, path: {path}, val_sum: {val_sum}")
                if val_sum == int(op[1]):
                    if path != []:
                        path_lst.append(path)
                    tree.deleteTheLeaf(army)
                    
        if path_lst == []:
            print("No paths were removed.")
        else:
            for index, path in enumerate(path_lst):
                print(f"{index+1}) {'->'.join(map(str, path))} = {sum(path)}")
                    
        # print(f">>> army_lst: {army_lst}")
        print('-'*50)
        print("(City A) After the war:")
        if tree.root is not None:
            printTree90(tree.root)
        else:
            print("City A has fallen!")
            break
        
tree = BinarySearchTree()
data = input("Enter <Create City A (BST)>/<Create conditions and deploy the army>: ").split('/')
# "100 70 200 34 80 300/L 250,EQ 250,M 250"
# "1 6 8 7 8 0 2 3 10/L 5,M 5"
# "555 222 888 777 444 000 555/L 789879"
# "0 -1 0 -2 -30 -8 -99 -7 -6/L -40,M -99,EQ 100"
# "9 8 7 6 7 8 9/L 30,M 30,EQ 30"
# "1 2 3/EQ 6,EQ 5,EQ 4,EQ 3"
# "1 1 1 1 1 1 1/M 1,L 1,EQ 1"
num_lst = [int(i) for i in data[0].split()]
op_lst = data[1].split(',')
for i in num_lst:
    tree.create(i)
assaultCityA(tree, op_lst)