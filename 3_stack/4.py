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

    def pop(self):
        return self.items.pop()
        self.size -= 1

    def peek(self):
        return self.items[-1]

    def isEmpty(self):
        return self.items == []


def count_visible_trees(trees):
    stack = []
    count = 0
    for height in trees:
        while stack and stack[-1] <= height:
            stack.pop()
        stack.append(height)
    return len(stack)


user_input = input("Enter Input : ")
user_input = list(user_input.split(','))
user_input = [user_input[i].split(' ') for i in range(len(user_input))]

tree_stack = Stack()
seen_trees = []

for command in user_input:
    if command[0] == 'A':
        tree_stack.push(int(command[1]))
    elif command[0] == 'B':
        seen_trees.append(count_visible_trees(tree_stack.items))

for count in seen_trees:
    print(count)
