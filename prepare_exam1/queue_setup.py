class Queue:
    def __init__(self,list = []):
        if list != None: self.items = list
        else: self.items = []

    def deQueue(self):
        return self.items.pop(0)
    
    def enQueue(self, value):
        self.items.append(value)

    def size(self):
        return len(self.items)
    
    def isEmpty(self):
        return self.items == []
    
    def isHack(self):
        return "Yes"
    
    def hack(self):
        return self.isHack()
    
    def whatIsHack(self):
        return self.hack()
    
    