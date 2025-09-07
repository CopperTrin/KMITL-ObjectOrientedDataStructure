'''
 * กลุ่มที่  : 24010116
 * 66010289 ตฤณ ขุนเณร
 * chapter : 4	item : 4	ครั้งที่ : 0002
 * Assigned : Thursday 11th of July 2024 10:55:49 AM --> Submission : Monday 15th of July 2024 09:59:15 PM	
 * Elapsed time : 6423 minutes.
 * filename : 4.py
 ณ ร้านกาแฟแห่งหนึ่งมีบาริสต้า 2 คน จะมีลูกค้าเข้ามาในร้านเวลา (si) บาริสต้าจะทำกาแฟให้ลูกค้าแต่ละคนในเวลา (pi) ที่ต่างกัน ดังนั้นจะมีคนที่รอคิวอยู่ แสดงลำดับลูกค้าที่ได้กาแฟ และคนที่รอคิวเพื่อจะสั่งกาแฟนานที่สุดรอกี่นาที ถ้าไม่ต้องรอคิวเลยให้แสดง No waiting



ตัวอย่างข้อมูลเข้า

Log : 0,3/0,7/2,3/7,7/10,5/10,1

คำอธิบาย

ลูกค้าคนที่ 1 เข้ามาในเวลาที่ 0 และสั่งกาแฟที่ทำนาน 3 นาที 

ลูกค้าคนที่ 2 เข้ามาในเวลาที่ 0 และสั่งกาแฟที่ทำนาน 7 นาที 

ลูกค้าคนที่ 3 เข้ามาในเวลาที่ 2 และสั่งกาแฟที่ทำนาน 3 นาที 

ลูกค้าคนที่ 4 เข้ามาในเวลาที่ 7 และสั่งกาแฟที่ทำนาน 7 นาที 

ลูกค้าคนที่ 5 เข้ามาในเวลาที่ 10 และสั่งกาแฟที่ทำนาน 5 นาที 

ลูกค้าคนที่ 6 เข้ามาในเวลาที่ 10 และสั่งกาแฟที่ทำนาน 1 นาที 



ไทม์ไลน์

เวลา(t)    เหตุการณ์

0    ลูกค้าคนที่ 1 และ 2 เข้ามาในร้านและสั่งกาแฟ

2    ลูกค้าคนที่ 3 เข้ามาในร้าน

3    ลูกค้าคนที่ 1 ได้กาแฟ ลูกค้าคนที่ 3 สั่งกาแฟหลังจากรอคิวไป 1 นาที

6    ลูกค้าคนที่ 3 ได้กาแฟ

7    ลูกค้าคนที่ 2 ได้กาแฟ ลูกค้าคนที่ 4 เข้ามาในร้านและสั่งกาแฟ

10    ลูกค้าคนที่ 5 และ 6 เข้ามาในร้าน ลูกค้าคนที่ 5 สั่งกาแฟ

14    ลูกค้าคนที่ 4 ได้กาแฟ ลูกค้าคนที่ 6 สั่งกาแฟหลังจากรอคิวไป 4 นาที

15    ลูกค้าคนที่ 5 และ 6 ได้กาแฟ



ผลลัพธ์ 

Time 3 customer 1 get coffee  

Time 6 customer 3 get coffee  

Time 7 customer 2 get coffee  

Time 14 customer 4 get coffee  

Time 15 customer 5 get coffee  

Time 15 customer 6 get coffee  

The customer who waited the longest is : 6

The customer waited for 4 minutes

Testcase student: #1/7 1
 ***Cafe***
Log : 0,3/0,7/2,3/7,7/10,5/10,1
Time 3 customer 1 get coffee  
Time 6 customer 3 get coffee  
Time 7 customer 2 get coffee  
Time 14 customer 4 get coffee  
Time 15 customer 5 get coffee  
Time 15 customer 6 get coffee  
The customer who waited the longest is : 6
The customer waited for 4 minutes

Testcase student: #2/7 2
 ***Cafe***
Log : 0,1/1,1/2,1/3,1/4,1/5,1
Time 1 customer 1 get coffee  
Time 2 customer 2 get coffee  
Time 3 customer 3 get coffee  
Time 4 customer 4 get coffee  
Time 5 customer 5 get coffee  
Time 6 customer 6 get coffee  
No waiting

Testcase student: #3/7 3
 ***Cafe***
Log : 0,1/0,1/1,1/1,1/2,1/2,1
Time 1 customer 1 get coffee  
Time 1 customer 2 get coffee  
Time 2 customer 3 get coffee  
Time 2 customer 4 get coffee  
Time 3 customer 5 get coffee  
Time 3 customer 6 get coffee  
No waiting


'''
class Queue:
    def __init__(self, list=None):
        if list is None:
            self.items = []
        else:
            self.items = list

    def enQueue(self, i):
        self.items.append(i)

    def deQueue(self):
        return self.items.pop(0)
    
    def isEmpty(self):
        return self.items == []

    def size(self):
        return len(self.items)
    
    def peek(self):
        if not self.isEmpty():
            return self.items[0]
        else:
            return None

print(" ***Cafe***")
user_input = input("Log : ")
user_input = user_input.split("/")
user_input = [list(map(int, order.split(','))) for order in user_input]

def cafe(all_order):
    barista_1 = Queue()
    barista_2 = Queue()
    all_order_queue = Queue([[i, order[0], order[1]] for i, order in enumerate(all_order, start=1)])
    time = 0
    waiting_times = {}
    max_waiting_time = 0
    longest_waiting_customer = None
    
    while not all_order_queue.isEmpty() or not (barista_1.isEmpty() and barista_2.isEmpty()):
        if not barista_2.isEmpty() or not barista_1.isEmpty():
            if not barista_1.isEmpty() and not barista_2.isEmpty():
                if barista_2.peek()[2] == time and barista_1.peek()[2] == time:
                    if barista_1.peek()[0] < barista_2.peek()[0]:
                        print(f"Time {time} customer {barista_1.peek()[0]} get coffee")
                        barista_1.deQueue()
                        print(f"Time {time} customer {barista_2.peek()[0]} get coffee")
                        barista_2.deQueue()
                        
                    else:
                        print(f"Time {time} customer {barista_2.peek()[0]} get coffee")
                        barista_2.deQueue()
                        print(f"Time {time} customer {barista_1.peek()[0]} get coffee")
                        barista_1.deQueue()
                elif barista_2.peek()[2] == time:
                    print(f"Time {time} customer {barista_2.peek()[0]} get coffee")
                    barista_2.deQueue()
                elif barista_1.peek()[2] == time:
                    print(f"Time {time} customer {barista_1.peek()[0]} get coffee")
                    barista_1.deQueue()
            else:
                if not barista_2.isEmpty() and barista_2.peek()[2] == time:
                    print(f"Time {time} customer {barista_2.peek()[0]} get coffee")
                    barista_2.deQueue()
                if not barista_1.isEmpty() and barista_1.peek()[2] == time:
                    print(f"Time {time} customer {barista_1.peek()[0]} get coffee")
                    barista_1.deQueue()

        if barista_2.isEmpty() and not all_order_queue.isEmpty() and all_order_queue.peek()[1] <= time:
            customer_no, arrival_time, brew_time = all_order_queue.deQueue()
            waiting_time = time - arrival_time
            barista_2.enQueue([customer_no, arrival_time, time + brew_time])
            waiting_times[customer_no] = waiting_time
            if waiting_time > max_waiting_time:
                max_waiting_time = waiting_time
                longest_waiting_customer = customer_no
        if barista_1.isEmpty() and not all_order_queue.isEmpty() and all_order_queue.peek()[1] <= time:
            customer_no, arrival_time, brew_time = all_order_queue.deQueue()
            waiting_time = time - arrival_time
            barista_1.enQueue([customer_no, arrival_time, time + brew_time])
            waiting_times[customer_no] = waiting_time
            if waiting_time > max_waiting_time:
                max_waiting_time = waiting_time
                longest_waiting_customer = customer_no
                
        time += 1
    if longest_waiting_customer == None:
        print("No waiting")
    else:
        print(f"The customer who waited the longest is : {longest_waiting_customer}")
        print(f"The customer waited for {max_waiting_time} minutes")

cafe(user_input)
