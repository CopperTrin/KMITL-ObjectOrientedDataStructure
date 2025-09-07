'''
 * กลุ่มที่  : 24010116
 * 66010289 ตฤณ ขุนเณร
 * chapter : 4	item : 5	ครั้งที่ : 0004
 * Assigned : Thursday 11th of July 2024 10:55:56 AM --> Submission : Tuesday 16th of July 2024 09:46:08 AM	
 * Elapsed time : 7130 minutes.
 * filename : 5.py

 พี่ซันฟงได้รับคำสั่งจากอาจารย์ให้ออกโจทย์เขียนโปรแกรมให้แก่น้องๆ พี่จึงกลับไปนอนคิดที่บ้าน รู้สึกตัวอีกทีก็อยู่ในห้องมืดๆ พี่สามารถมองเห็นและเดินไปยังพื้นที่ที่อยู่ติดกันได้ (4 ทิศ เหนือ ใต้ ออก ตก) พี่จะต้องหาประตูทางออกจากฝันเพื่อไปส่งโจทย์ให้กับอาจารย์ ต่อมาพี่ก็คิดวิธีในการเดินหาประตูทางออกได้โดยใช้วิธีหาแบบ Breadth First Search โดยพี่จะเริ่มยืนในจุดเริ่มต้นแล้วมองหาและจำทางเริ่มจากทิศเหนือ ทิศตะวันออก ทิศใต้ ทิศตะวันตก ตามลำดับ แล้วเดินไปยังช่องถัดไปแล้วหาใหม่ ในเมื่อคิดวิธีออกแล้วพี่จึงต้องการโปรแกรมที่จะบอกพี่ว่าสามารถไปถึงทางออกได้หรือพี่จะต้องติดอยู่ในฝันไปตลอดกาล ปัญหาคือพี่ขี้เกียจเขียนโค้ด พี่เลยอยากให้น้องๆเขียนโค้ดให้พี่หน่อย เขียนสวยๆกะทัดรัด ไม่งั้นจะส่งกลับไปเขียนใหม่
โดยรายละเอียดโปรแกรมจะมีดังนี้
Input
รับความกว้าง ความสูง และแผนที่ โดยแผนที่แต่ละบรรทัดจะขั้นด้วย ','
ตัวอย่าง input: 3 3 F__,##_,O__
จะมีความหมายว่าแผนที่กว้าง 3 สูง 3 และแผนที่จะเป็นแบบนี้
F__
##_
O__
ภายในแผนที่
'F' แทนตำแหน่งเริ่มต้นของพี่
'O' แทนประตูทางออก
'_' แทนพื้นที่ที่สามารถเดินได้
ตัวอักษรอื่นๆทั้งหมดแทนกำแพง ไม่สามารถเดินไปที่ช่องนั้นได้
Output
หากไม่มีพี่ (F) อยู่ในห้องหรือแผนที่ที่ใส่เข้ามาไม่ตรงกับขนาดของ width ให้แสดงว่า "Invalid map input."
แสดง queue ระหว่างหาทางออก
ถ้าหาทางออกเจอให้แสดงว่า "Found the exit portal."
ถ้าหาไม่เจอให้แสดงว่า "Cannot reach the exit portal."

Testcase student: #1/12 1
Enter width, height, and room: 6 4 F__###,##_###,##__##,###__O
Queue: [(0, 0)]
Queue: [(1, 0)]
Queue: [(2, 0)]
Queue: [(2, 1)]
Queue: [(2, 2)]
Queue: [(3, 2)]
Queue: [(3, 3)]
Queue: [(4, 3)]
Found the exit portal.

Testcase student: #2/12 Bigger Area
Enter width, height, and room: 8 6 ########,##___###,##_F_###,##____##,##_##_O_,##______
Queue: [(3, 2)]
Queue: [(3, 1), (4, 2), (3, 3), (2, 2)]
Queue: [(4, 2), (3, 3), (2, 2), (4, 1), (2, 1)]
Queue: [(3, 3), (2, 2), (4, 1), (2, 1), (4, 3)]
Queue: [(2, 2), (4, 1), (2, 1), (4, 3), (2, 3)]
Queue: [(4, 1), (2, 1), (4, 3), (2, 3)]
Queue: [(2, 1), (4, 3), (2, 3)]
Queue: [(4, 3), (2, 3)]
Queue: [(2, 3), (5, 3)]
Queue: [(5, 3), (2, 4)]
Queue: [(2, 4), (5, 4)]
Queue: [(5, 4), (2, 5)]
Found the exit portal.

Testcase student: #3/12 Mid Fing
Enter width, height, and room: 3 3 ###,######F,###
Invalid map input.

Testcase student: #4/12 Less Path
Enter width, height, and room: 3 3 F__,##_,O_
Invalid map input.

Testcase student: #5/12 Only One
Enter width, height, and room: 1 1 F
Queue: [(0, 0)]
Cannot reach the exit portal.

Testcase student: #6/12 There
Enter width, height, and room: 2 1 FO
Queue: [(0, 0)]
Found the exit portal.

Testcase student: #7/12 Enclose #input : 6 4 F__###,__####,_#####,__#O##
This testcase is hidden.
Testcase student: #8/12 Where am I # input : 3 3 ___,_O_,___
This testcase is hidden.
Testcase student: #9/12 Barrier
Enter width, height, and room: 5 3 __|__,F_|_O,__|__
Queue: [(0, 1)]
Queue: [(0, 0), (1, 1), (0, 2)]
Queue: [(1, 1), (0, 2), (1, 0)]
Queue: [(0, 2), (1, 0), (1, 2)]
Queue: [(1, 0), (1, 2)]
Queue: [(1, 2)]
Cannot reach the exit portal.

Testcase student: #10/12 Bridge
Enter width, height, and room: 10 7 F_____\...,===\___\..,...#\___\.,....#|___|,...#/___/.,===/___/..,O_____/...
Queue: [(0, 0)]
Queue: [(1, 0)]
Queue: [(2, 0)]
Queue: [(3, 0)]
Queue: [(4, 0)]
Queue: [(5, 0), (4, 1)]
Queue: [(4, 1), (5, 1)]
Queue: [(5, 1)]
Queue: [(6, 1), (5, 2)]
Queue: [(5, 2), (6, 2)]
Queue: [(6, 2)]
Queue: [(7, 2), (6, 3)]
Queue: [(6, 3), (7, 3)]
Queue: [(7, 3), (6, 4)]
Queue: [(6, 4), (8, 3), (7, 4)]
Queue: [(8, 3), (7, 4), (6, 5), (5, 4)]
Queue: [(7, 4), (6, 5), (5, 4)]
Queue: [(6, 5), (5, 4)]
Queue: [(5, 4), (5, 5)]
Queue: [(5, 5)]
Queue: [(5, 6), (4, 5)]
Queue: [(4, 5), (4, 6)]
Queue: [(4, 6)]
Queue: [(3, 6)]
Queue: [(2, 6)]
Queue: [(1, 6)]
Found the exit portal.

Testcase student: #11/12 Maze # input : 8 6 F______#,#####_##,________,_#_##_#_,_###___#,___O####
This testcase is hidden.
Testcase student: #12/12 Invalid Input : 3 3 FO_
This testcase is hidden.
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
    
    def __str__(self):
        result_list = list()
        for item in self.items:
            result_list.append(f'({item[0]}, {item[1]})')
        result_string = 'Queue: ['
        result_string += (', ').join(result_list)
        result_string += ']'
        return result_string

user_input = input("Enter width, height, and room: ")
# user_input = "10 7 F_____\...,===\___\..,...#\___\.,....#|___|,...#/___/.,===/___/..,O_____/..."
user_input = user_input.split(" ")
maze_size = [int(user_input[0]), int(user_input[1])]
user_input = user_input[2:]
maze_map = user_input[0].split(",")

def validate_maze_size(maze_map,maze_size):
    if len(maze_map) != maze_size[1]:
        return False
    else:
        for row in maze_map:
            if len(row) != maze_size[0]:
                return False
                break
    return True

def find_exit(maze_map):
    visited = list()
    bfs_queue = Queue()
    found_exit = False
    for row in range(len(maze_map)):
        for col in range(len(maze_map[row])):
            if maze_map[row][col] == 'F':
                visited.append([col,row])
                bfs_queue.enQueue([col,row])
    if bfs_queue.isEmpty():
        print("Invalid map input.")
        return
    while found_exit == False:
        if bfs_queue.isEmpty():
            print("Cannot reach the exit portal.")
            break
        print(bfs_queue)
        current_pos = bfs_queue.deQueue()
        if current_pos[1] - 1 >= 0 and maze_map[current_pos[1] - 1][current_pos[0]] == '_' and [current_pos[0],current_pos[1] - 1] not in visited:
            bfs_queue.enQueue([current_pos[0],current_pos[1] - 1])
            visited.append([current_pos[0],current_pos[1] - 1])
        elif current_pos[1] - 1 >= 0 and maze_map[current_pos[1] - 1][current_pos[0]] == 'O' and [current_pos[0],current_pos[1] - 1] not in visited:
            print("Found the exit portal.")
            found_exit = True
        if current_pos[0] + 1 < maze_size[0] and maze_map[current_pos[1]][current_pos[0] + 1] == '_' and [current_pos[0] + 1,current_pos[1]] not in visited:
            bfs_queue.enQueue([current_pos[0] + 1,current_pos[1]])
            visited.append([current_pos[0] + 1,current_pos[1]])
        elif current_pos[0] + 1 < maze_size[0] and maze_map[current_pos[1]][current_pos[0] + 1] == 'O' and [current_pos[0] + 1,current_pos[1]] not in visited:
            print("Found the exit portal.")
            found_exit = True
        if current_pos[1] + 1 < maze_size[1] and maze_map[current_pos[1] + 1][current_pos[0]] == '_' and [current_pos[0],current_pos[1] + 1] not in visited:
            bfs_queue.enQueue([current_pos[0],current_pos[1] + 1])
            visited.append([current_pos[0],current_pos[1] + 1])
        elif current_pos[1] + 1 < maze_size[1] and maze_map[current_pos[1] + 1][current_pos[0]] == 'O' and [current_pos[0],current_pos[1] + 1] not in visited:
            print("Found the exit portal.")
            found_exit = True
        if current_pos[0] - 1 >= 0 and maze_map[current_pos[1]][current_pos[0] - 1] == '_' and [current_pos[0] - 1,current_pos[1]] not in visited:
            bfs_queue.enQueue([current_pos[0] - 1,current_pos[1]])
            visited.append([current_pos[0] - 1,current_pos[1]])
        elif current_pos[0] - 1 >= 0 and maze_map[current_pos[1]][current_pos[0] - 1] == 'O' and [current_pos[0] - 1,current_pos[1]] not in visited:
            print("Found the exit portal.")
            found_exit = True
            

if validate_maze_size(maze_map,maze_size): find_exit(maze_map)
else : print("Invalid map input.")
