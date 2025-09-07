class Stack:
    def init(self, list = None):
        if list :self.items = list
        else :self.items = []
    
    def push(self, value):
        self.items.append(value)

    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[-1]
    
    def size(self):
        return len(self.items)
    
    def isEmpty(self):
        return self.items == []