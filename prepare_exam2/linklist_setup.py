class Node:
    def __init__(self, data = None, next = None) :
        self.data = data
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

    def append_first(self, data):
        node = Node(data, self.head)
        self.head = node

    def append_last(self,data):
        if not self.head: 
            self.append_first(data)
            return
        itr = self.head
        while itr.next:
            itr = itr.next

        itr.next = Node(data)

    def append_at(self, index, data):
        if not self.head: 
            self.append_first(data)
            return
        itr = self.head
        for i in range(index-1): 
            if itr.next : itr = itr.next
        node = Node(data,itr.next)
        itr.next = node

    def remove_at(self, index):
        if index == 0:
            self.head == self.head.next
            return
        itr = self.head
        for i in range(index-1): 
            if itr.next : itr = itr.next
        itr.next = itr.next.next

    def __str__(self):
        result = ''
        itr = self.head
        while itr: 
            result += (f'{str(itr.data)} --> ') if itr.next else (f'{str(itr.data)}')
            itr = itr.next
        return result
    
l = LinkedList()
l.append_first('i hate')
l.append_last("n")
l.append_last("i")
l.append_last("g")
l.append_last("g")
l.append_at(6,"a")
l.remove_at(0)
print(l.head.data)
print(l)