class Queue:
    def __init__(self,list = None):
        if list != None: self.items = list
        else: self.items = []
    
    def deQueue(self):
        return self.items.pop(0)
    
    def enQueue(self, value):
        self.items.append(value)

    def isEmpty(self):
        return self.items == []
    
    def size(self):
        return len(self.items)
    
def get_digit_value(value, digit):
    for i in range(digit-1):
        value //= 10
    return value % 10

def count_digit(value):
    i = 0
    while value > 0:
        value //= 10
        i += 1
    return i
    
def radix_sort(list):
    result = Queue(list)
    max_digit = count_digit(max(list))
    qDigit = [Queue(), Queue(), Queue(), Queue(), Queue(),
              Queue(), Queue(), Queue(), Queue(), Queue()]
    for i in range(1, max_digit+1):
        while not result.isEmpty():
            num = result.deQueue()
            num_digit_i = get_digit_value(num, i)
            qDigit[num_digit_i].enQueue(num)
        for i in qDigit:
            while not i.isEmpty(): result.enQueue(i.deQueue())
    return result.items
user_input = ("123 789 19 20 1590 128").split(" ")
user_input = [int(i) for i in user_input]
print(radix_sort(user_input))
