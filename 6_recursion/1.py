'''
****** ห้ามใช้ For , While  ( ให้ฝึกเอาไว้ เนื่องจากถ้าเจอตอนสอบจะได้ 0 )

หา Factorial ของ input ที่รับมา โดยใช้ Recursive
Testcase student: #1/4 1
Enter Number : 0
0! = 1

Testcase student: #2/4 2
Enter Number : 1
1! = 1

Testcase student: #3/4 3
Enter Number : 5
5! = 120


'''

def factorial(num):
    if num == 0 or num == 1:
        return 1
    else:
        return num * factorial(num-1)
    
user_input = int(input("Enter Number : "))
print(f"{user_input}! = {factorial(user_input)}")
