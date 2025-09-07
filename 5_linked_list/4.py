'''
ให้ตรวจสอบว่า linked list มีการวนซ้ำหรือไม่ และ แสดงผลลัพธ์ตามตัวอย่าง

โดยมีการรับ input ดังนี้

1. append ->   A <int> คือ เพิ่มข้อมูลต่อท้าย linked list

2. set_next -> S <index1(int):index2(str)> คือการ set node.next ของ node index ที่1 ให้ชี้ไป node index ที่2

ซึ่งหากไม่มี  node index ที่1 ใน linked list ให้แสดง error และหากไม่มี node index ที่2 ใน linked list ให้ทำการ append nodeใหม่เข้าไปใน linked list โดยมี value = index2

Testcase student: #1/11 1
Enter input : A 0,A 1,S 2:0
0
0->1
Error! {index not in length}: 2
No Loop
0->1

Testcase student: #2/11 2
Enter input : A 0,A 1,S 0:2
0
0->1
index not in length, append : 2
No Loop
0->1->2

Testcase student: #3/11 3
Enter input : A 0,A 1,S 1:0
0
0->1
Set node.next complete!, index:value = 1:1 -> 0:0
Found Loop

Testcase student: #4/11 4
Enter input : S 0:0
Error! {list is empty}
No Loop
Empty

Testcase student: #5/11 5
Enter input : A 0,A 3,A 5,A 7,A 9,S 2:0
0
0->3
0->3->5
0->3->5->7
0->3->5->7->9
Set node.next complete!, index:value = 2:5 -> 0:0
Found Loop

Testcase student: #6/11 6
Enter input : A 0,A 1,A 2,S 0:2
0
0->1
0->1->2
Set node.next complete!, index:value = 0:0 -> 2:2
No Loop
0->2

Testcase student: #7/11 7
Enter input : S 0:0,A 0,A 0,A 0,S 0:5,S 0:3,A 5,S 2:1
Error! {list is empty}
0
0->0
0->0->0
index not in length, append : 5
Set node.next complete!, index:value = 0:0 -> 3:5
0->5->5
Set node.next complete!, index:value = 2:5 -> 1:5
Found Loop

Testcase student: #8/11 8
Enter input : S 0:0,A 0
Error! {list is empty}
0
No Loop
0

Testcase student: #9/11 9
Enter input : A 0,A -1,A -1,S 2:2
0
0->-1
0->-1->-1
Set node.next complete!, index:value = 2:-1 -> 2:-1
Found Loop


'''

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def append(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        self.print_list()

    def set_next(self, index1, index2):
        if index1 >= self.length:
            print(f"Error! {{index not in length}}: {index1}")
            return
        
        node1 = self.get_node(index1)
        if index2 >= self.length:
            print(f"index not in length, append : {index2}")
            node2 = Node(index2)
            self.tail.next = node2
            self.tail = node2
            self.length += 1
        else:
            node2 = self.get_node(index2)
        
        node1.next = node2

    def get_node(self, index):
        current = self.head
        for _ in range(index):
            current = current.next
        return current

    def detect_loop(self):
        slow = self.head
        fast = self.head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                print("Found Loop")
                return True
        
        print("No Loop")
        return False

    def print_list(self):
        current = self.head
        if not current:
            print("Empty")
            return

        values = []
        while current:
            values.append(str(current.value))
            current = current.next
        print("->".join(values))


def process_input(input_str):
    commands = input_str.split(",")
    ll = LinkedList()
    
    for command in commands:
        if command.startswith("A"):
            _, value = command.split()
            ll.append(int(value))
        elif command.startswith("S"):
            _, indices = command.split()
            index1, index2 = map(int, indices.split(":"))
            ll.set_next(index1, index2)
    
    ll.detect_loop()
    ll.print_list()

user_input = input("Enter input : ")
process_input(user_input)
