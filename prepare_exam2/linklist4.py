""" 
กฤษฎาได้มีไอเดียสุดบรรเจิดคือการสร้างโปรแกรม Text Editor แบบ VIM ขึ้นมาใช้งานเอง โดยโปรแกรมนี้จะมีอยู่แค่ 1 Mode คือ Command Mode (inputของเรานั่นแหละ) โดยจะมีคำสั่งอยู่ 5 แบบ คือ Insert (I) , Left (L) , Right (R) , Backspace (B) และ Delete (D) (โดยความสามารถของคำสั่งต่างๆจะอธิบายด้านล่าง) แต่กฤษฎาไม่มีความสามารถทางด้านการสร้างโปรแกรมเลย กฤษฎาจึงได้มาขอร้องน้องๆที่เรียนอยู่วิศวกรรมคอมพิวเตอร์ ให้ช่วยสร้างโปรแกรม Text Editor ที่กฤษฎาต้องการให้หน่อย โดยผลลัพธ์ให้แสดงออกมาเป็น word ที่เหลืออยู่จาก Command ที่เราใส่ลงไป พร้อมกับตำแหน่งของ Cursor

***** อธิบาย Input 5 แบบ *****

1.  I <word > :   เป็นการนำ word ลงไปใส่ในตำแหน่งของ Cursor ปัจจุบัน หลังจากใส่ word เสร็จ ตำแหน่งของ Cursor จะมาอยู่ด้านหลังของ word ที่ใส่ลงไป

2.  L              :   เป็นการเลื่อน Cursor จากตำแหน่งปัจจุบันไปทางด้านซ้าย 1 ตำแหน่ง หากอยู่ทางซ้ายสุดอยู่แล้วจะไม่เกิดผลอะไร

3.  R             :   เป็นการเลื่อน Cursor จากตำแหน่งปัจจุบันไปทางด้านขวา 1 ตำแหน่ง หากอยู่ทางขวาสุดอยู่แล้วจะไม่เกิดผลอะไร

4.  B             :   เป็นการลบ word 1 ตัวทางด้านซ้ายของ Cursor หากอยู่ทางซ้ายสุดอยู่แล้วจะไม่เกิดผลอะไร

5.  D             :   เป็นการลบ word 1 ตัวทางด้านขวาของ Cursor หากอยู่ทางขวาสุดอยู่แล้วจะไม่เกิดผลอะไร


Enter Input : I Apple,I Bird,I Cat
Apple Bird Cat | 

Enter Input : I Apple,I Bird,I Cat,L
Apple Bird | Cat 

Enter Input : I Apple,I Bird,I Cat,L,L
Apple | Bird Cat 

Enter Input : I Apple,I Bird,I Cat,L,L,L,L,L
| Apple Bird Cat 

Enter Input : I Apple,I Bird,I Cat,L,L,R
Apple Bird | Cat 

Enter Input : I Apple,I Bird,I Cat,L,L,R,B
Apple | Cat 

Enter Input : I Apple,I Bird,L,L,R,D,D
Apple | 

Enter Input : L,R,I ABC,I DE,L,I FGHI
ABC FGHI | DE 

Enter Input : I A,I B,L,L,R,D,D,L,L,R,I BCD,L,L,B,D,R,R,L,L
| BCD 

Enter Input : I I,I KMITL,L,L,R,I Love
I Love | KMITL 

Enter Input : I I,I KMITL,L,L,R,I Love,D,I DataStructure,L,L,R,L,R,B,I Hate
I Hate | DataStructure

"""


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.previous = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.cursor = None

    def __str__(self):
        if self.isEmpty():
            return "Empty"
        cur, s = self.head, str(self.head.value) + " "
        while cur.next != None:
            if cur == self.cursor:
                s += "| "
            s += str(cur.next.value) + " "
            cur = cur.next
        if cur == self.cursor:
                s += "| "
        return s

    def reverse(self):
        if self.isEmpty():
            return "Empty"
        cur, s = self.tail, str(self.tail.value) + " "
        while cur.previous != None:
            s += str(cur.previous.value) + " "
            cur = cur.previous
        return s

    def isEmpty(self):
        return self.head == None

    def append(self, item):
        #Code Here
        new_node = Node(item)
        if self.isEmpty():
            self.cursor = self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.previous = self.tail
            self.tail = new_node
 
    def insert_right(self, item):
        new_node = Node(item)
        if self.isEmpty() and self.cursor == None:
            self.cursor = self.head = self.tail = new_node
        else:
            # cursor is point to the last link list
            if self.cursor.next == None:
                self.cursor.next = new_node
                new_node.previous = self.cursor
                self.cursor = self.tail = new_node
            else:
                self.cursor.next.previous = new_node
                new_node.next = self.cursor.next
                self.cursor.next = new_node
                new_node.previous = self.cursor
                
                
                self.cursor = new_node

    def move_cursor_left(self):
        if self.isEmpty() and self.cursor == None:
            # print("self.isEmpty() and self.cursor == None")
            return 
        else:
            if self.cursor.previous == None:
                # print("self.cursor.previous == None")
                return
            else:
                
                # print("move left | ", self.cursor.value, self.cursor.previous.value)
                self.cursor = self.cursor.previous
                

    def move_cursor_right(self):
        if self.isEmpty() and self.cursor == None:
            return 
        else:
            if self.cursor.next == None:
                return
            else:
                self.cursor = self.cursor.next
    
    def remove_left(self):
        if self.isEmpty() and self.cursor == None:
            return
        else:
            if self.cursor.previous == None:
                return
            elif self.cursor.previous.value == 'EMPTY':
                return
            elif self.cursor.next == None:
                self.cursor.previous.next = None
                self.cursor = self.tail = self.cursor.previous
            else:
                self.cursor.previous.next = self.cursor.next
                self.cursor.next.previous = self.cursor.previous
                self.cursor = self.cursor.previous

    def remove_right(self):
        if self.isEmpty() and self.cursor == None:
            return
        else:
            if self.cursor.next == None:
                return
            elif self.cursor.next.next == None:
                self.cursor.next = None
            else:
                self.cursor.next.next.previous = self.cursor
                self.cursor.next = self.cursor.next.next

                # self.cursor.next = self.cursor.next.next
                # self.cursor.next.previous = self.cursor


L = LinkedList()
L.insert_right('EMPTY')
inp = input('Enter Input : ').split(',')
for i in inp:
    # print(i)
    if i[0] == 'I':
        L.insert_right(i.split()[-1])
    elif i[0] == 'L':
        L.move_cursor_left()
    elif i[0] == 'R':
        L.move_cursor_right()
    elif i[0] == 'B':
        L.remove_left()
    elif i[0] == 'D':
        L.remove_right()
    else:
        pass
    
    # print(i, '=> ', str(L))
    # print()

print(str(L).replace('EMPTY', '').strip())