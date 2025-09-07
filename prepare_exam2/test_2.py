class Node:
    def __init__(self, value, next = None, previous = None):
        self.value = value
        self.next = next
        self.previous = previous

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def isEmpty(self):
        return self.head == None

    def size(self):
        itr = self.head
        count = 0

        while itr:
            count += 1
            itr = itr.next
        return count
    
    def index(self, value):
        itr = self.head
        index = 0
        while itr:
            if itr.value == value:
                return index
            index += 1
            itr = itr.next
        return -1
    
    def add_first(self, value):
        node = Node(value)
        if self.isEmpty():
            node = self.head = self.tail
            return
        node.next = self.head
        self.head.previous = node
        self.head = node

    def append(self, value):
        node = Node(value)
        if self.isEmpty():
            node = self.head = self.tail
            return
        node.previous = self.tail
        self.tail.next = node
        self.tail = node