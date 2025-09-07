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
4 ['E', '_', 'I', 'S', '_', 'E', 'A', 'S', 'Y'] ['U', 'E', 'U'] []
5 ['_', 'I', 'S', '_', 'E', 'A', 'S', 'Y'] ['U', 'E', 'U', 'E'] []
6 ['I', 'S', '_', 'E', 'A', 'S', 'Y'] ['U', 'E', 'U', 'E', '_'] []
7 ['S', '_', 'E', 'A', 'S', 'Y'] ['E', 'U', 'E', '_', 'I'] []

"""


class Queue:
    def __init__(self, items=None, counter=0, wait_time=0, max_queue=99) -> None:
        if items:
            self.items = items
        else:
            self.items = []

        self.counter = counter
        self.wait_time = wait_time
        self.max_queue = max_queue

    def enQueue(self, item):
        self.items.append(item)

    def deQueue(self):
        return self.items.pop(0)

    def isEmpty(self):
        return self.items == []
    
    def size(self):
        return len(self.items)
    
    def run_queue(self):
        if not self.isEmpty():
            self.counter+=1
            if self.counter >= self.wait_time:
                self.counter = 0
                return self.deQueue()
                
            return None
        return None

    def show_queue(self):
        return self.items
    
    def is_available(self):
        return self.size() < self.max_queue

main_queue = Queue(counter=0, wait_time=1, max_queue=99)
sub_queue1 = Queue(counter=0, wait_time=3, max_queue=5)
sub_queue2 = Queue(counter=0, wait_time=2, max_queue=5)

sequence, total_time = input("Enter people and time : ").split()
for c in sequence:
    main_queue.enQueue(c)

for i in range(int(total_time)):
    item = main_queue.run_queue()
    if item != None:
        if sub_queue1.is_available():
            sub_queue1.enQueue(item)
        elif sub_queue2.is_available():
            sub_queue2.enQueue(item)
    
    print(f"{i} {main_queue.show_queue()} {sub_queue1.show_queue()} {sub_queue2.show_queue()}")
    _ = sub_queue1.run_queue()
    _ = sub_queue2.run_queue()

    




