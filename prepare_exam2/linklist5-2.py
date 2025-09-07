""" 
ให้น้องๆใช้ Linked List (เขียนเป็น class)  ในการทำ Radix Sort  (มีอยู่ในสไลด์เรียน 2 หน้าสุดท้าย)  ในรูปแบบมากไปน้อย

โดยผลลัพธ์ให้ออกมาเป็นการทำ Radix Sort แบบจำนวนรอบน้อยที่สุด และแสดงผลในแต่ละรอบว่าได้ผลลัพธ์เป็นอย่างไร  3 บรรทัดสุดท้ายจะเป็น 
( จำนวนรอบที่น้อยที่สุด , Data ก่อนทำ Radix Sort และ Data หลังทำ Radix Sort )

Enter Input : 64 8 216 512 27 729 0 1 343 125
------------------------------------------------------------
Round : 1
0 : 0 
1 : 1 
2 : 512 
3 : 343 
4 : 64 
5 : 125 
6 : 216 
7 : 27 
8 : 8 
9 : 729 
------------------------------------------------------------
Round : 2
0 : 8 1 0 
1 : 216 512 
2 : 729 27 125 
3 : 
4 : 343 
5 : 
6 : 64 
7 : 
8 : 
9 : 
------------------------------------------------------------
Round : 3
0 : 64 27 8 1 0 
1 : 125 
2 : 216 
3 : 343 
4 : 
5 : 512 
6 : 
7 : 729 
8 : 
9 : 
------------------------------------------------------------
3 Time(s)
Before Radix Sort : 64 -> 8 -> 216 -> 512 -> 27 -> 729 -> 0 -> 1 -> 343 -> 125
After  Radix Sort : 729 -> 512 -> 343 -> 216 -> 125 -> 64 -> 27 -> 8 -> 1 -> 0

Enter Input : 456 -789 0 -50384 15615 -1 72
------------------------------------------------------------
Round : 1
0 : 0 
1 : -1 
2 : 72 
3 : 
4 : -50384 
5 : 15615 
6 : 456 
7 : 
8 : 
9 : -789 
------------------------------------------------------------
Round : 2
0 : 0 -1 
1 : 15615 
2 : 
3 : 
4 : 
5 : 456 
6 : 
7 : 72 
8 : -50384 -789 
9 : 
------------------------------------------------------------
Round : 3
0 : 72 0 -1 
1 : 
2 : 
3 : -50384 
4 : 456 
5 : 
6 : 15615 
7 : -789 
8 : 
9 : 
------------------------------------------------------------
Round : 4
0 : 456 72 0 -1 -50384 -789 
1 : 
2 : 
3 : 
4 : 
5 : 15615 
6 : 
7 : 
8 : 
9 : 
------------------------------------------------------------
Round : 5
0 : 456 72 0 -1 -789 
1 : 15615 
2 : 
3 : 
4 : 
5 : -50384 
6 : 
7 : 
8 : 
9 : 
------------------------------------------------------------
5 Time(s)
Before Radix Sort : 456 -> -789 -> 0 -> -50384 -> 15615 -> -1 -> 72
After  Radix Sort : 15615 -> 456 -> 72 -> 0 -> -1 -> -789 -> -50384

Enter Input : -1 -9 -3 -6 -5 -4 -7 0 -8 -2 3 2 5 1 4 9 8 7 6
------------------------------------------------------------
Round : 1
0 : 0 
1 : 1 -1 
2 : 2 -2 
3 : 3 -3 
4 : 4 -4 
5 : 5 -5 
6 : 6 -6 
7 : 7 -7 
8 : 8 -8 
9 : 9 -9 
------------------------------------------------------------
1 Time(s)
Before Radix Sort : -1 -> -9 -> -3 -> -6 -> -5 -> -4 -> -7 -> 0 -> -8 -> -2 -> 3 -> 2 -> 5 -> 1 -> 4 -> 9 -> 8 -> 7 -> 6
After  Radix Sort : 9 -> 8 -> 7 -> 6 -> 5 -> 4 -> 3 -> 2 -> 1 -> 0 -> -1 -> -2 -> -3 -> -4 -> -5 -> -6 -> -7 -> -8 -> -9

Enter Input : 0 0 0 0 0 0 0
------------------------------------------------------------
0 Time(s)
Before Radix Sort : 0 -> 0 -> 0 -> 0 -> 0 -> 0 -> 0
After  Radix Sort : 0 -> 0 -> 0 -> 0 -> 0 -> 0 -> 0
"""


class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None
        self.previous = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = self.tail = new_node
            return
        elif data >= 0: # positive insert at head
            new_node.next = self.head
            self.head.previous = new_node
            self.head = new_node
        else: # for neg num append to tail
            new_node.previous = self.tail
            self.tail.next = new_node
            self.tail = new_node

    def __str__(self):
        current = self.head
        result = []
        while current:
            result.append(str(current.data))
            current = current.next
        return " ".join(result)

    def print_reverse(self):
        current = self.tail
        result = []
        while current:
            result.append(str(current.data))
            current = current.previous
        return " ".join(result)


def radix_sort_with_negative(input_list, exp, base=10):
    digit_list = []
    is_pos = False
    is_neg = False
    buckets = [LinkedList() for _ in range(base)]
    for number in input_list:
        index = (abs(number) // exp) % base
        buckets[index].append(number)
        digit_list.append(index)

        if number >= 0:
            is_pos = True
        else:
            is_neg = True

    # print(digit_list)


    for i in range(base):
        if len(set(digit_list)) == 1 and exp == 1 and not (is_pos and is_neg):
            print(f"{i} : {buckets[i].print_reverse()}")
        else:    
            print(f"{i} : {buckets[i]}")

    result = []
    for i in range(base):
        tmp_pos = []
        tmp_neg = []
        current = buckets[i].head
        while current:
            # result.append(current.data)
            val = current.data
            if val >= 0:
                tmp_pos.append(val)
            else:
                tmp_neg.append(val)
            current = current.next

        result = result + tmp_pos[::-1] + tmp_neg

    pos_list = [num for num in result if num >= 0]
    neg_list = [num for num in result if num < 0]
    if len(set(digit_list)) == 1 and exp == 1 and not (is_pos and is_neg):
        # print("reverse")
        pos_list = pos_list[::-1]


    # result = pos_list + neg_list
    return pos_list, neg_list

def radix_sort(input_list):
    if not input_list:
        print("------------------------------------------------------------")
        print(f"0 Time(s)")
        print("Before Radix Sort : ")
        print("After  Radix Sort : ")
        return input_list
    
    original_input = input_list.copy()
    max_num = max(abs(num) for num in input_list)
    exp = 1
    round_count = 0
    base = 10
    pos_list = neg_list = None
    while max_num // exp > 0:
        round_count += 1
        print("------------------------------------------------------------")
        print(f"Round : {round_count}")
        pos_list, neg_list = radix_sort_with_negative(input_list, exp, base)
        input_list = pos_list + neg_list
        exp *= base
        
    if pos_list == None:
        input_list = original_input
    else:
        input_list = pos_list[::-1] + neg_list
    print("------------------------------------------------------------")
    print(f"{round_count} Time(s)")
    print("Before Radix Sort :", " -> ".join(map(str, original_input)))
    print("After  Radix Sort :", " -> ".join(map(str, input_list)))
    return input_list


input_data = input("Enter Input : ").split()
input_list = list(map(int, input_data))
radix_sort(input_list)


