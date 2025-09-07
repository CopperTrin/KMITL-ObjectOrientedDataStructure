""" 
ให้น้องๆเขียนโปรแกรมรับ input เป็นวงเล็บ โดยมีรูปแบบดังนี้  วงเล็บเปิด :  (  กับ  [    วงเล็บปิด :  )  กับ  ]   โดยให้หาว่าถ้าหากนำวงเล็บมาจับคู่กัน จะครบทุกคู่หรือไม่  
โดยให้แสดงผลลัพธ์ที่บอกว่าคู่วงเล็บที่ Input เข้ามานั้น Match กันหรือไม่

Enter Input : ()[]
Parentheses : Matched ! ! !

Enter Input : [](]
Parentheses : Unmatched ! ! !


(((()[]))

(()[]))))


"""


class Stack:
    def __init__(self, items=None) -> None:
        if items:
            self.items = items
        else:
            self.items = []

    def pop(self):
        return self.items.pop()

    def push(self, item):
        self.items.append(item)

    def peek(self):
        return self.items[-1]

    def isEmpty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

def check_pair(open, close):
    return (open == '(' and close == ')') or (open == '[' and close == ']') or (open == '{' and close == '}')

paren = input('Enter Input : ')
stack = Stack()
is_unmatch = False
for p in paren:
    if p in '({[':
        stack.push(p)
    elif p in ')}]':
        if not stack.isEmpty():
            last = stack.pop()
            if not check_pair(last, p):
                is_unmatch = True
                break
            else:
                continue
        else:
            is_unmatch = True
    else:
        print('Found unk')
        
if not stack.isEmpty():
    is_unmatch = True

if is_unmatch:
    print('Parentheses : Unmatched ! ! !')
else:
    print('Parentheses : Matched ! ! !')