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

        #CODE HERE
        itr = self.head
        while itr.next:
            itr = itr.next
        itr.next = Node(value)

    

    def removeLast(self):

        #CODE HERE
        if self.head  == None: return "Error!!!"

        if self.head.next == None:
            self.head = None
            return
        
        itr =  self.head
        while itr.next.next: itr = itr.next
        itr.next = None

    def rename(self, newName):

        #CODE HERE
        if self.head == None : 
            print("Error!!!")
            return
        if self.head.next == None :
            self.head.value = newName
            return
        else :
            itr = self.head
            while itr.next != None :
                 itr = itr.next
            itr.value = newName

            
    def printList(self):
        result = ''
        itr = self.head
        while itr:
            result += f"{str(itr.value)} --> " if itr.next else f"{str(itr.value)}"
            itr = itr.next
        print(result)

    

    def printListWithNoDuplicate(self):

        result = ''
        itr = self.head
        while itr:
            if str(itr.value) not in result:
                if itr.next and (str(itr.next.value)  not in result):
                    result += f"{str(itr.value)} --> " 
                else: result += f"{str(itr.value)}"
            itr = itr.next
        print(result)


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



