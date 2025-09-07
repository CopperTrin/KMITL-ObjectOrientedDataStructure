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
    def __init__(self,list = []):
        if list != None: self.items = list
        else: self.items = []
        

    def push(self,value):
        self.items.append(value)

    def pop(self):
        return self.items.pop()
    
    def size(self):
        return len(self.items)
    
    def peek(self):
        return self.items[-1]
    
    def isEmpty(self):
        return self.items == []
    
user_input = "(()[]))))"
stack = Stack()
un_match = False
def check_paren(open,close):
    paren_dic = {'(':')','[':']'}
    return paren_dic[open] == close


for bracket in user_input:
    if bracket in "()[]":
        if bracket in "([": stack.push(bracket)
        elif bracket in ")]":
            if stack.isEmpty(): 
                un_match = True
                break
            last_open = stack.peek()
            if check_paren(last_open, bracket):
                stack.pop()
            else : 
                un_match = True
                break

if stack.isEmpty() and not un_match:print("MATCH")
elif un_match : print("NOT MATCH")
else: print("NOT MATCH")