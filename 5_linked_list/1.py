'''
วันหนึ่งนายที่มาก่อน y แต่หลัง w อยากลองทดสอบเสียงจึงไล่คีย์โน้ต โด เร มี ฟา ซอน ลา ที แต่เขาไม่ชอบที่ร้องซ้ำคีย์เดิม และมีคีย์อยู่ในหัวใจ แต่คนอื่นในจักรวาลมักจะให้คีย์ที่ไม่ถูกใจเขา เขาจึงอยากวอนขอให้โปรแกรมเมอร์ระดับจักรวาลช่วยเขียนโปรแกรมนี้ขึ้นมา โดยการทำงานมีดังนี้

อินพุทแรก จะรับคีย์โน้ตโดยสามารถซ้ำกันได้ และคั่นด้วยช่องว่าง

อินพุทที่สอง จะรับ serie of operation และจะคั่นด้วยคอมม่า โดยมี 3 รูปแบบดังนี้

D(Delete) : ให้ทำการลบตัวหลังสุดของ LinkedList

R(Rename) : ให้เปลี่ยนคีย์โน้ตตัวหลังสุดของ LinkedList ตามที่ป้อนมา เช่น R mi แปลว่า เปลี่ยนจาก … เป็น mi

A(Add) : ให้เพิ่มคีย์โน้ตตามที่ป้อมมา เช่น A mi แปลว่า เพิ่มโน้ต mi ต่อท้าย LinkedList



ด้วยการรับมาในครั้งเดียว แบ่ง อินพุททั้ง 2 ด้วยเครื่องหมาย / 

ให้แสดงผล LinkedList 3 ครั้ง โดยมีรูปแบบเป็นไปตาม Test Case

ก่อนจะทำตาม operation ต่างๆที่ป้อนมา

หลังจากทำตาม operation

LinkedList ที่ไม่มีข้อมูลซ้ำกัน


สามารถเพิ่มโค้ดในบรรทัดที่เขียนว่า #CODE HERE หรือเพิ่ม method ในคลาส LinkedList ได้


****Note****

-หากมี Error เกิดขึ้นในระหว่างที่ทำ operation ให้แสดงคำว่า Error!!! ทันที

-ถ้า LinkedList ว่าง ให้แสดงคำว่า LinkedList is empty!




*******ห้ามใช้ List! ให้ใช้ class Node ในการทำ Linked List เท่านั้น*********
class Node:

    def __init__(self,value=None,next=None):

        self.value = value

        self.next = next


class LinkList:

    def __init__(self):

        self.head = None

    

    def appendHead(self,value):

        node = Node(value,self.head)

        self.head = node


    def appendLast(self,value):

        if self.head is None:

            self.appendHead(value)

            return

        #CODE HERE

    

    def removeLast(self):

        #CODE HERE


    def rename(self, newName):

        #CODE HERE

            


    def printList(self):

        #CODE HERE

    

    def printListWithNoDuplicate(self):

        #CODE HERE


def convertToLinkList(ls):

    #CODE HERE

    


print("*** My Favourite Keynote ***")

inputl = input("Enter Input / List of operation : ").split('/')

listSong = [ele for ele in inputl[0].strip().split(' ')]

operations = [ele for ele in inputl[1].strip().split(", ")]



myLinkList = convertToLinkList(listSong)

myLinkList.printList()

#CODE HERE

myLinkList.printList()

myLinkList.printListWithNoDuplicate()

Testcase student: #1/10 1
*** My Favourite Keynote ***
Enter Input / List of operation : doh re mi fa so la ti / A doh, A re, D, R fa
doh -> re -> mi -> fa -> so -> la -> ti
doh -> re -> mi -> fa -> so -> la -> ti -> fa
doh -> re -> mi -> fa -> so -> la -> ti

Testcase student: #2/10 2
*** My Favourite Keynote ***
Enter Input / List of operation : doh re fa so ti / D, D, D, A mi
doh -> re -> fa -> so -> ti
doh -> re -> mi
doh -> re -> mi

Testcase student: #3/10 3
*** My Favourite Keynote ***
Enter Input / List of operation : re doh so / D, D, R doh, A re, R mi
re -> doh -> so
doh -> mi
doh -> mi

Testcase student: #4/10 4
*** My Favourite Keynote ***
Enter Input / List of operation : doh re fa so ti / D, D, D, D, D, D, D
doh -> re -> fa -> so -> ti
Error!!!
Error!!!
Linklist is empty!
Linklist is empty!

Testcase student: #5/10 5
*** My Favourite Keynote ***
Enter Input / List of operation : doh / R mi
doh
mi
mi

Testcase student: #6/10 6
*** My Favourite Keynote ***
Enter Input / List of operation : doh / D, R mi, R fa
doh
Error!!!
Error!!!
Linklist is empty!
Linklist is empty!

Testcase student: #7/10 7
*** My Favourite Keynote ***
Enter Input / List of operation : doh re so la ti / A ti, A ti, R mi
doh -> re -> so -> la -> ti
doh -> re -> so -> la -> ti -> ti -> mi
doh -> re -> so -> la -> ti -> mi

Testcase student: #8/10 8
*** My Favourite Keynote ***
Enter Input / List of operation : doh doh re / A re, R doh
doh -> doh -> re
doh -> doh -> re -> doh
doh -> re

Testcase student: #1/10 1
Enter Input : AP I,AP Love,AP KMITL,AP 2020
Linked List : I Love KMITL 2020 
Linked List Reverse : 2020 KMITL Love I 

Testcase student: #2/10 2
Enter Input : PO -999,PO 999,PO 0,AP KMITL,PO 999,PO 0
Out of Range | Empty
Out of Range | Empty
Out of Range | Empty
Out of Range | KMITL 
Success | KMITL -> Empty
Linked List : Empty
Linked List Reverse : Empty

Testcase student: #3/10 3
Enter Input : SI,AH 2020,SI,AH KMITL,SI,AH LOVE,SI,AH I,SI
Linked List size = 0 : Empty
Linked List size = 1 : 2020 
Linked List size = 2 : KMITL 2020 
Linked List size = 3 : LOVE KMITL 2020 
Linked List size = 4 : I LOVE KMITL 2020 
Linked List : I LOVE KMITL 2020 
Linked List Reverse : 2020 KMITL LOVE I 

Testcase student: #4/10 4
Enter Input : SI,IS 0 KMITL,SI,SE 0,SE KMITL,ID 0,ID KMITL,PO 0,SI,IS -999 CE,SI
Linked List size = 0 : Empty
Linked List size = 1 : KMITL 
Not Found 0 in KMITL 
Found KMITL in KMITL 
Index (0) = -1 : KMITL 
Index (KMITL) = 0 : KMITL 
Success | KMITL -> Empty
Linked List size = 0 : Empty
Linked List size = 1 : CE 
Linked List : CE 
Linked List Reverse : CE 

Testcase student: #5/10 5
Enter Input : AP 0,AP 1,AP 2,AP 3,SI,IS -1 KMITL,SI,ID KMITL
Linked List size = 4 : 0 1 2 3 
Linked List size = 5 : 0 1 2 KMITL 3 
Index (KMITL) = 3 : 0 1 2 KMITL 3 
Linked List : 0 1 2 KMITL 3 
Linked List Reverse : 3 KMITL 2 1 0 

Testcase student: #6/10 6
Enter Input : AP 0,AP 1,AP 2,AP 3,SI,IS 999 KMITL,SI
Linked List size = 4 : 0 1 2 3 
Linked List size = 5 : 0 1 2 3 KMITL 
Linked List : 0 1 2 3 KMITL 
Linked List Reverse : KMITL 3 2 1 0 

Testcase student: #7/10 7
Enter Input : AH 3,AH 2,AH 1,AH 0,SI,IS -3 KMITL,SI
Linked List size = 4 : 0 1 2 3 
Linked List size = 5 : 0 KMITL 1 2 3 
Linked List : 0 KMITL 1 2 3 
Linked List Reverse : 3 2 1 KMITL 0 

Testcase student: #8/10 8
Enter Input : AP 0,AP 1,AP 2,AP 3,SI,IS -999 KMITL,SI
Linked List size = 4 : 0 1 2 3 
Linked List size = 5 : KMITL 0 1 2 3 
Linked List : KMITL 0 1 2 3 
Linked List Reverse : 3 2 1 0 KMITL 


'''
class Node:

    def __init__(self,value=None,next=None):

        self.value = value

        self.next = next


class LinkList:

    def __init__(self):

        self.head = None

    

    def appendHead(self,value):

        node = Node(value,self.head)

        self.head = node


    def appendLast(self,value):

        if self.head is None:

            self.appendHead(value)

            return

        itr = self.head

        while itr.next:
            itr = itr.next

        itr.next = Node(value, None)
    

    def removeLast(self):
        if self.head == None :
            print("Error!!!")
            return
        if self.head.next == None :
            self.head = None
            return
        else :
            p = self.head
            while p.next.next != None :
                 p = p.next
            p.next = None

    def rename(self, newName):
        if self.head == None : 
            print("Error!!!")
            return
        if self.head.next == None :
            self.head.value = newName
            return
        else :
            p = self.head
            while p.next != None :
                 p = p.next
            p.value = newName

    def printList(self):
        if self.head is None:
            print("Linklist is empty!")
            return
        itr = self.head
        llstr = ''
        while itr:
            llstr += str(itr.value)+' -> ' if itr.next else str(itr.value)
            itr = itr.next
        print(llstr)

    

    def printListWithNoDuplicate(self):
        if self.head is None:
            print("Linklist is empty!")
            return
        itr = self.head
        llstr = ''
        last_unique_pos = -1
        while itr:
            if str(itr.value) in llstr:
                if itr.next is None and last_unique_pos != -1:
                    llstr = llstr[:last_unique_pos]
                itr = itr.next
                continue
            last_unique_pos = len(llstr) + len(str(itr.value))
            llstr += str(itr.value) + ' -> ' if itr.next else str(itr.value)
            itr = itr.next
        print(llstr)

def convertToLinkList(ls):
    temp_link_list = LinkList()
    for itr in ls:
        temp_link_list.appendLast(itr)
    return temp_link_list

    

print("*** My Favourite Keynote ***")

listSong_and_operations = input("Enter Input / List of operation : ").split(' / ')
# listSong_and_operations = "doh re mi fa so la ti / A doh, A re, D, R fa".split(' / ')
listSong = listSong_and_operations[0].split(' ')
operations = listSong_and_operations[1].split(', ')
operations = [itr.split(' ') for itr in operations]
# print(listSong)
# print(operations)

myLinkList = convertToLinkList(listSong)

myLinkList.printList()

for itr in operations:
    if itr[0] == 'A':
        myLinkList.appendLast(itr[1])
    elif itr[0] == 'D':
        myLinkList.removeLast()
    elif itr[0] == 'R':
        myLinkList.rename(itr[1])

myLinkList.printList()

myLinkList.printListWithNoDuplicate()