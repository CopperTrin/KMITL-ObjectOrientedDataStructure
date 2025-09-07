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
    
    

user_input = input("Enter Input : ")
user_input = list(user_input.split(','))
user_input = [user_input[i].split(' ') for i in range(len(user_input))]
EN_queue = Queue()
ES_queue = Queue()

for i in user_input:
    if i[0] == 'EN': EN_queue.enQueue(i[1])
    elif i[0] =='ES': ES_queue.enQueue(i[1])
    else:
        if EN_queue.isEmpty() and ES_queue.isEmpty():print("Empty")
        elif not ES_queue.isEmpty():  print(ES_queue.deQueue())
        else: print(EN_queue.deQueue())