""" 
จำลองการเลื่อนแถวคอยภายในเวลาที่กำหนดโดยใช้ class queue

โดยที่มีแถวหลัก 1 แถวยาวกี่คนก็ได้

แถวหน้า cashier 1 ยาว 5 คน โดยที่คนนี้จะใช้เวลา 3 นาทีในการคิดค่าบริการ

แถวหน้า cashier 2 ยาว 5 คน โดยที่คนนี้จะใช้เวลา 2 นาทีในการคิดค่าบริการ

ลูกค้าจะ move แถวทุกๆ 1 นาที โดยหากแถว 1 ว่างจะไปก่อนหากเต็มจึงไปแถว 2

จงแสดง นาที [แถวหลัก] [แถว cashier 1] [แถว cashier 2]


Enter people and time : HELLO_WORLD 13
1 ['E', 'L', 'L', 'O', '_', 'W', 'O', 'R', 'L', 'D'] ['H'] []
2 ['L', 'L', 'O', '_', 'W', 'O', 'R', 'L', 'D'] ['H', 'E'] []
3 ['L', 'O', '_', 'W', 'O', 'R', 'L', 'D'] ['H', 'E', 'L'] []
4 ['O', '_', 'W', 'O', 'R', 'L', 'D'] ['E', 'L', 'L'] []
5 ['_', 'W', 'O', 'R', 'L', 'D'] ['E', 'L', 'L', 'O'] []
6 ['W', 'O', 'R', 'L', 'D'] ['E', 'L', 'L', 'O', '_'] []
7 ['O', 'R', 'L', 'D'] ['L', 'L', 'O', '_', 'W'] []
8 ['R', 'L', 'D'] ['L', 'L', 'O', '_', 'W'] ['O']
9 ['L', 'D'] ['L', 'L', 'O', '_', 'W'] ['O', 'R']
10 ['D'] ['L', 'O', '_', 'W', 'L'] ['R']
11 [] ['L', 'O', '_', 'W', 'L'] ['R', 'D']
12 [] ['L', 'O', '_', 'W', 'L'] ['D']
13 [] ['O', '_', 'W', 'L'] ['D']


Enter people and time : QUEUE_IS_EASY 7
1 ['U', 'E', 'U', 'E', '_', 'I', 'S', '_', 'E', 'A', 'S', 'Y'] ['Q'] []
2 ['E', 'U', 'E', '_', 'I', 'S', '_', 'E', 'A', 'S', 'Y'] ['Q', 'U'] []
3 ['U', 'E', '_', 'I', 'S', '_', 'E', 'A', 'S', 'Y'] ['Q', 'U', 'E'] []
4 ['E', '_', mi'I', 'S', '_', 'E', 'A', 'S', 'Y'] ['U', 'E', 'U'] []
5 ['_', 'I', 'S', '_', 'E', 'A', 'S', 'Y'] ['U', 'E', 'U', 'E'] []
6 ['I', 'S', '_', 'E', 'A', 'S', 'Y'] ['U', 'E', 'U', 'E', '_'] []
7 ['S', '_', 'E', 'A', 'S', 'Y'] ['E', 'U', 'E', '_', 'I'] []

"""

class Queue:
    def __init__(self,list = None):
        if list != None: self.items = list
        else: self.items = []

    def deQueue(self):
        return self.items.pop(0)
    
    def enQueue(self, value):
        self.items.append(value)

    def size(self):
        return len(self.items)
    
    def isEmpty(self):
        return self.items == []
    
user_input = ("QUEUE_IS_EASY 7").split(' ')
main = Queue([i for i in user_input[0]])
queue1 = Queue()
queue2 = Queue()
cashier1_timer = 0
cashier2_timer = 0
for time in range(1,int(user_input[1])+1):
    if not queue1.isEmpty():
        cashier1_timer += 1
        if cashier1_timer == 3:
            queue1.deQueue()
            cashier1_timer = 0

    if not queue2.isEmpty():
        cashier2_timer += 1
        if cashier2_timer == 2:
            queue2.deQueue()
            cashier2_timer = 0

    if not main.isEmpty():
        if queue1.size() < 5:
            queue1.enQueue(main.deQueue())
        elif queue2.size() < 5:
            queue2.enQueue(main.deQueue())

    
    print(f"{time} {main.items} {queue1.items} {queue2.items}")