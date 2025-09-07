"""  
Arthur เป็นเด็กหนุ่มผู้หลงใหลในการเขียนโปรแกรมและการแก้ปริศนา หนึ่งวันหนึ่ง เขาได้รับ จดหมายลึกลับที่บอกว่าเขาถูกเชิญให้ไปที่เมืองปริศนา ซึ่งเป็นเมืองที่ถูกสร้างขึ้นมาจากโครงสร้างข้อมูล แบบ Linked List ทั้งหมด



เมื่อ Arthur มาถึงเมืองปริศนา เขาพบว่าที่นี่มีการจัดการแข่งขันเขียนโปรแกรม โดยมีเป้าหมายคือ การแก้ปริศนาและช่วยเหลือผู้อยู่อาศัยในเมืองปริศนาให้พ้นจากปัญหาต่างๆ ที่เกิดขึ้นจากโครงสร้าง ข้อมูลที่ซับซ้อน Arthur ได้รับภารกิจแรกคือการแก้ปัญหาการจัดเรียงข้อมูลใน Linked List เพื่อทำให้ข้อมูลเรียงลำดับถูกต้อง



ระดับความยาก : ง่ายคดๆ



หมายเหตุ:

- หลักการจัดวางคือ ตัวเลข, ตัวอักษรพิมพ์ใหญ่, ตัวอักษรพิมพ์เล็ก (คุ้นๆไหมมันคืออะไร?)

- ไม่อนุญาตให้ใช้ .sort() เพราะตรวจ code นะจ๊ะ

Enter unsorted Linked List: 5 4 3 2 1 0
Before: 5 -> 4 -> 3 -> 2 -> 1 -> 0
After : 0 -> 1 -> 2 -> 3 -> 4 -> 5


Enter unsorted Linked List: 9 3 2 90 2 -1 3 8 2 3
Before: 9 -> 3 -> 2 -> 90 -> 2 -> -1 -> 3 -> 8 -> 2 -> 3
After : -1 -> 2 -> 2 -> 2 -> 3 -> 3 -> 3 -> 8 -> 9 -> 90

Enter unsorted Linked List: z x y a c b
Before: z -> x -> y -> a -> c -> b
After : a -> b -> c -> x -> y -> z


Enter unsorted Linked List: A g W Z b a P Q Y i l
Before: A -> g -> W -> Z -> b -> a -> P -> Q -> Y -> i -> l
After : A -> P -> Q -> W -> Y -> Z -> a -> b -> g -> i -> l


Enter unsorted Linked List: settle nationalism note technique persist herd sculpture heat flatware jury
Before: settle -> nationalism -> note -> technique -> persist -> herd -> sculpture -> heat -> flatware -> jury
After : flatware -> heat -> herd -> jury -> nationalism -> note -> persist -> sculpture -> settle -> technique

"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        if next is None:
            self.next = None
        else:
            self.next = next

class LinkedList:
    def __init__(self):
        self.head = None
        self.total_size = 0

    def __str__(self):
        if self.isEmpty():
            return "Empty"
        cur, s = self.head, str(self.head.value) + " "
        while cur.next != None:
            s += str(cur.next.value) + " "
            cur = cur.next
        return s

    def isEmpty(self):
        return self.head == None

    def append(self, item):
        # Code Here
        p = Node(item)
        if self.head == None:
            self.head = p
        else:
            t = self.head
            while t.next != None:
                t = t.next
            t.next = p
        self.total_size += 1

    def addHead(self, item):
        # Code Here
        p = Node(item)
        if self.head == None:
            self.head = p
        else:
            t = self.head
            p.next = t
            self.head = p
        self.total_size+=1
        
    def search(self, item):
        # Code Here
        crr = self.head

        while crr != None:
            if crr.value == item:
                return "Found"
            crr = crr.next
        return "Not Found"

    def index(self, item):
        crr = self.head
        c = 0
        while crr != None:
            if crr.value == item:
                return c
            crr = crr.next
            c += 1
        return -1

    def size(self):
        # Code Here
        return self.total_size

    def pop(self, pos):

        if pos == 0:
            if self.head == None:
                return 'Out of Range'
            else:
                self.head = self.head.next
                return 'Success'

        crr = self.head
        c = 1
        while crr != None and crr.next != None:
            if c == pos:
                p = crr.next
                crr.next = p.next
                p = None
                return 'Success'
            crr = crr.next
            c += 1
        return 'Out of Range'
    
    def bubbleSort(self):
        is_swap = True

        while is_swap:
            is_swap = False
            current = self.head

            while current.next:
                if current.value > current.next.value:
                    tmp = current.next.value
                    current.next.value = current.value
                    current.value = tmp
                    is_swap = True
                current = current.next

    def printList(self):
        if self.isEmpty():
            return "Empty"
        cur, s = self.head, [str(self.head.value)]
        while cur.next != None:
            # s += "-"+str(cur.next.value) + " -> "
            s.append(str(cur.next.value))
            cur = cur.next
        print(" -> ".join(s))
        # return s
    
L = LinkedList()
inp = input('Enter unsorted Linked List: ').split(' ')
for i in inp:
    L.append(i)

print("Before: ", end='')
L.printList()
L.bubbleSort()
print("After : ", end='')
L.printList()