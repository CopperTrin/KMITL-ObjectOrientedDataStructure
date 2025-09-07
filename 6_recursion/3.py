'''
****** ห้ามใช้ For , While  ( ให้ฝึกเอาไว้ เนื่องจากถ้าเจอตอนสอบจะได้ 0 )

เขียน Recursive เพื่อหาว่าเลขตั้งแต่ 0 จนถึง ( 2^(input) ) - 1 นั้นมีตัวอะไรบ้าง  หากเป็นเลขติดลบให้แสดงผลเป็น Only Positive & Zero Number ! ! ! 

*** ตัวอย่างเช่น ถ้าหาก input = 2 ก็ต้องแสดงผลลัพธ์เป็น 00 , 01 , 10 , 11
Testcase student: #1/6 1
Enter Number : -1
Only Positive & Zero Number ! ! !

Testcase student: #2/6 2
Enter Number : 0
0

Testcase student: #3/6 3
Enter Number : 1
0
1

Testcase student: #4/6 4
Enter Number : 4
0000
0001
0010
0011
0100
0101
0110
0111
1000
1001
1010
1011
1100
1101
1110
1111


'''
def generate_binary_representations(n):
    if n < 0:
        return "Only Positive & Zero Number ! ! !"
    elif n == 0:
        return "0"
    else:
        return '\n'.join(generate_binary_strings(n))

def generate_binary_strings(n):
    if n == 0:
        return ['']
    else:
        smaller = generate_binary_strings(n - 1)
        return ['0' + s for s in smaller] + ['1' + s for s in smaller]

inp = int(input("Enter Number : "))
print(generate_binary_representations(inp))
