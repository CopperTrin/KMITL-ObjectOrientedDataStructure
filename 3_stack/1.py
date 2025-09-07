class Stack:
    def __init__(self, list = None):
        if list == None:
            self.items = []
        else:
            self.items = list
        self.size = len(self.items)

    def push(self, i):
        self.items.append(i)
        self.size += 1

    def pop(self):
        return self.items.pop()
        self.size -= 1
    
    def peek(self):
        return self.items[ -1]
    
    def isEmpty(self):
        return self.items == []
    
user_input = input("Enter Input : ")
user_input = list(user_input.split(','))
user_input = [user_input[i].split(' ') for i in range(len(user_input))]
result_stack = Stack()

for i in range(len(user_input)):
    if user_input[i][0] == 'A':
        result_stack.push(user_input[i][1])
        print(f'Add = {user_input[i][1]} and Size = {len(result_stack.items)}')
    else:
        if result_stack.isEmpty():
            print(-1)
        else: print(f'Pop = {result_stack.pop()} and Index = {len(result_stack.items)}')
        
print("Value in Stack = ",end="")
if result_stack.isEmpty():
    print("Empty")
else : 
    for i in result_stack.items:
        print(i, end=" ")
     

