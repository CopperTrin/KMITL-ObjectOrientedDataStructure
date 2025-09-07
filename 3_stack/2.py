class Stack:
    def __init__(self, list=None):
        if list is None:
            self.items = []
        else:
            self.items = list
        self.size = len(self.items)

    def push(self, i):
        self.items.append(i)
        self.size += 1
        return i

    def pop(self):
        if not self.isEmpty():
            self.size -= 1
            return self.items.pop()
        else:
            return -1

    def peek(self):
        return self.items[-1] if not self.isEmpty() else -1

    def isEmpty(self):
        return self.items == []

    def delete(self, value):
        removed_items = []
        while value in self.items:
            self.items.remove(value)
            self.size -= 1
            removed_items.append(value)
        return removed_items if removed_items else -1

    def less_than_delete(self, value):
        to_remove = [x for x in self.items if x < value]
        if not to_remove:
            return -1
        for x in to_remove:
            self.items.remove(x)
            self.size -= 1
        return to_remove

    def more_than_delete(self, value):
        to_remove = [x for x in self.items if x > value]
        if not to_remove:
            return -1
        for x in to_remove:
            self.items.remove(x)
            self.size -= 1
        return to_remove

# user_input = "A 0,A 0,A 1,A 6,A 5,P,P,P,D 6,LD 0,D 0"
user_input = input("Enter Input : ")
user_input = list(user_input.split(','))
user_input = [user_input[i].split(' ') for i in range(len(user_input))]
result_stack = Stack()

def ManageStack(stack, manage_command):
    for i in manage_command:
        command = i[0]
        if command == 'A': print(f"Add = {stack.push(int(i[1]))}")
        elif command == 'P':
            if stack.isEmpty(): print("-1")
            else: print(f"Pop = {stack.pop()}")
        elif command == 'D':
            if stack.isEmpty(): print("-1")
            result = stack.delete(int(i[1]))
            if result == -1: continue
            else:
                for items in result: 
                    print(f"Delete = {items}")
        elif command == 'LD':
            if stack.isEmpty(): print("-1")
            value = int(i[1])
            result = stack.less_than_delete(value)
            if result == -1: continue
            else:
                result.reverse()
                for item in result:
                    print(f"Delete = {item} Because {item} is less than {value}")
        elif command == 'MD':
            if stack.isEmpty(): print("-1")
            value = int(i[1])
            result = stack.more_than_delete(value)
            if result == -1: continue
            else:
                result.reverse()
                for item in result:
                    print(f"Delete = {item} Because {item} is more than {value}")

    return f"Value in Stack = {stack.items}"

print(ManageStack(result_stack, user_input))
