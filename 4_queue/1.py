class Queue:
    def __init__(self, list = None):
        if list == None:
            self.items = []
        else:
            self.items = list

    def enQueue(self, i):
        self.items.append(i)

    def deQueue(self):
        return self.items.pop(0)
    
    def isEmpty(self):
        return self.items == []

    def size(self):
        return len(self.items)
    
    def __str__(self):
        if self.isEmpty():
            return "Empty"
        return ', '.join(self.items)
    
user_input = input("Enter Input : ")
user_input = list(user_input.split(','))
user_input = [user_input[i].split(' ') for i in range(len(user_input))]
q = Queue()
dequeue_q = Queue()

for i in range(len(user_input)):
    if user_input[i][0] == 'E':
        q.enQueue(user_input[i][1])
        print(q)
    elif user_input[i][0] == 'D':
        if q.isEmpty(): print("Empty")
        else:
            if not q.isEmpty():dq = q.deQueue()
            dequeue_q.enQueue(dq)
            print(f'{dq} <- ',end="")
            print(q)
print(f'{dequeue_q} : {q}')