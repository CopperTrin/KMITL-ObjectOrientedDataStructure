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
        current = self.head
        
        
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