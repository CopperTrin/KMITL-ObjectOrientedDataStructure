'''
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

def generate_binary(n):
    if n == 0: return ['']
    else:
        smaller = generate_binary(n-1)
        return ['0' + s for s in smaller] + ['1' + s for s in smaller]
    
print('\n'.join(generate_binary(int(input("")))))
