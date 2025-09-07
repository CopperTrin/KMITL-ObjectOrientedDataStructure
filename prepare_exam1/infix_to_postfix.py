""" 
ให้รับ Input เป็น  Infix  และแสดงผลลัพธ์ออกมาเป็น  Postfix  
โดยจะมี Operator  5  แบบ  ได้แก่  +   -   *   /   ^

Enter Infix : a+b
Postfix : ab+

Enter Infix : a+b*c
Postfix : abc*+

Enter Infix : a*b+c
Postfix : ab*c+

Enter Infix : a+b*c-d
Postfix : abc*+d-

Enter Infix : a+b*c-(d/e+f)*g
Postfix : abc*+de/f+g*-

Enter Infix : A+(B*C-(D/E^F)*G)*H
Postfix : ABC*DEF^/G*-H*+

Enter Infix : K+L-M*N+(O^P)*W/U/V*T+Q
Postfix : KL+MN*-OP^W*U/V/T*+Q+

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
    
    def __str__(self) -> str:
        return "".join(self.items)

def convert_to_val(prefix):
    val_dict = {
        "^": 5,
        "*": 4,
        "/": 4,
        "+": 3,
        "-": 3,
        "(": -1,
        ")": -1
    }
    return val_dict[prefix]

prefix = input("Enter Infix : ") + ")"
stack = Stack(['('])
output = []
for pre in prefix:
    
    if pre in '+-*/^':
        if not stack.isEmpty():
            while not stack.isEmpty() and convert_to_val(stack.peek()) >= convert_to_val(pre):
                output.append(stack.pop())

            stack.push(pre)
        else:
            stack.push(pre)
    elif pre in '(':
        stack.push(pre)
    elif pre in ')':
        while not stack.isEmpty():
            last = stack.pop()
            if last != '(':
                output.append(last)
            else:
                break
    else:
        output.append(pre)

    res = "".join(output)
    print(f"expression: {pre}, stack {stack}, output {res}")

print("Postfix :", "".join(output))