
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
    def __init__(self,list = None):
        if list == None:
            self.items = []
        else:
            self.items = list

    def push(self, value):
        self.items.append(value)

    def pop(self):
        return self.items.pop()
    
    def peek(self):
        return self.items[-1]
    
    def isEmpty(self):
        return self.items == []
    
    def size(self):
        return len(self.items)
    

def get_symbol_value(symbol):
    symbol_value_dict = {
        "^":4,
        "/":3,
        "*":3,
        "-":2,
        "+":2,
        "(":1,
        ")":1
    }
    return symbol_value_dict[symbol] 

infix = input("Enter input : ")
stack = Stack()
result = ""

for char in infix:
    if not char in "+-*/^()": result+=char
    elif char in "+-*/^":
        if stack.isEmpty(): stack.push(char)
        else:
            while not stack.isEmpty() and get_symbol_value(stack.peek()) >= get_symbol_value(char):
                result += f"{stack.pop()}"
            stack.push(char)

    elif char == "(": stack.push(char)
    elif char == ")":
        while not stack.isEmpty():
            pop = stack.pop()
            if pop == "(": break
            else: result += f"{pop}"

while not stack.isEmpty(): 
    if stack.peek() in "()": stack.pop()
    else : result += f"{stack.pop()}"
print(result)
print(stack.items)