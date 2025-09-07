import time
import tracemalloc
import psutil
import os

class AVL:
    class Node:
        def __init__(self, room_number, path):
            self.room_number = room_number
            self.path = path
            self.left = None
            self.right = None
            self.height = self.setHeight()
        
        def __str__(self):
            return str(f"{self.room_number} {self.path}")
        
        def setHeight(self):
            a = self.getHeight(self.left)
            b = self.getHeight(self.right)
            self.height = 1 + max(a, b)
            return self.height
    
        def getHeight(self, node):
            return -1 if node is None else node.height
    
        def balanceValue(self):
            return self.getHeight(self.left) - self.getHeight(self.right)
    def __init__(self):
        self.root = None

    def insert(self, index, path):
        self.root = self._insert(self.root, index, path)

    def _insert(self, node, index, path):
        if node is None:
            return self.Node(index, path)

        if index < node.room_number:
            node.left = self._insert(node.left, index, path)
        else:
            node.right = self._insert(node.right, index, path)

        node.setHeight()
        return self._rebalance(node)

    def delete(self, index):
        self.root = self._delete(self.root, index)

    def _delete(self, node, index):
        if node is None:
            print("Invalid Room Num : Can Not Found Room To Deletation")
            return node

        if index < node.room_number:
            node.left = self._delete(node.left, index)
        elif index > node.room_number:
            node.right = self._delete(node.right, index)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left

            temp = self._getMinValueNode(node.right)
            node.room_number = temp.room_number
            node.path = temp.path
            node.right = self._delete(node.right, temp.room_number)

        node.setHeight()
        return self._rebalance(node)

    def search(self, index):
        return self._search(self.root, index)

    def _search(self, node, index):
        if node is None or node.room_number == index:
            return node
        if index < node.room_number:
            return self._search(node.left, index)
        return self._search(node.right, index)

    def _getMinValueNode(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def _rebalance(self, node):
        balance = node.balanceValue()

        # Left heavy
        if balance > 1:
            if node.left.balanceValue() < 0:  # Left-Right case
                node.left = self._rotateLeft(node.left)
            return self._rotateRight(node)

        # Right heavy
        if balance < -1:
            if node.right.balanceValue() > 0:  # Right-Left case
                node.right = self._rotateRight(node.right)
            return self._rotateLeft(node)

        return node

    def _rotateLeft(self, z):
        y = z.right
        T2 = y.left

        # Rotation
        y.left = z
        z.right = T2

        # Update heights
        z.setHeight()
        y.setHeight()

        return y

    def _rotateRight(self, z):
        y = z.left
        T3 = y.right

        # Rotation
        y.right = z
        z.left = T3

        # Update heights
        z.setHeight()
        y.setHeight()

        return y
    
    def find_minimun(self):
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        return current.room_number
    
    def find_maximum(self):
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current.room_number
        
    def inorder(self):
        return self._inorder(self.root)

    def _inorder(self, node):
        if node is None:
            return []
        left_list = self._inorder(node.left)
        right_list = self._inorder(node.right)
        return left_list + [node] + right_list 
    
class Hotel(AVL):
    def __init__(self):
        super().__init__()
        self.amount = 0

def init_number_in_hotel(hotel, numbers):
    time = init_time()
    hotel = Hotel()
    for index in range(numbers):
        hotel.insert(index + 1, "no_0_0_0_0_1")
    hotel.amount = numbers
    result = {"status" : f"create {numbers} rooms", **finish_time(time)}
    return hotel, result

def guest_coming_in(hotel, cars, boats, airplanes, spaceships):
    time = init_time()
    number = 0
    most_room_number = hotel.amount
    hotel = Hotel()
    for spaceship in range(spaceships):
        for airplane in range(airplanes):
            for boat in range(boats):
                for car in range(cars):
                    number += 1
                    hotel.insert(number, f"no_{spaceship+1}_{airplane+1}_{boat+1}_{car+1}_0")
                    hotel.amount += 1
    for index in range(most_room_number):
        number += 1
        hotel.insert(number, f"no_0_0_0_0_1")
        hotel.amount += 1
    result = {"status" : f"add {cars * boats * airplanes * spaceships} guests", **finish_time(time)}
    return hotel, result

def add(hotel, room_number):
    time = init_time()
    if hotel.search(room_number):
        result = {"error" : f"There is already room {room_number}", **finish_time(time)}
        return result
    hotel.insert(room_number, "no_0_0_0_0_0 add manual")
    hotel.amount += 1
    result = {"status": f"add room {room_number}", **finish_time(time)}
    return result
    

def delete(hotel, room_number):
    time = init_time()
    if hotel.search(room_number) is None:
        result = {"error" : f"There isn't room {room_number}", **finish_time(time)}
        return result
    hotel.delete(room_number)
    hotel.amount -= 1
    result = {"status": f"remove room {room_number} success", **finish_time(time)}
    return result

def all_room(hotel):
    time = init_time()
    rooms_dict = {}
    all_room = hotel.inorder()
    for data in all_room:
        rooms_dict[f"{data.room_number}"] = data.path
    if all_room == []:
        rooms_dict["room"] = "Empty"
    result = {**rooms_dict, **finish_time(time)}
    return result

def search(hotel, room_number):
    time = init_time()
    if hotel.search(room_number) is None:
        result = {"error" : f"There isn't room {room_number}", **finish_time(time)}
        return result
    result = {"status": f"found room {room_number}", **finish_time(time)}
    return result

def search_empty(hotel): 
    time = init_time()
    number = hotel.find_maximum() - hotel.amount if hotel.find_maximum() else 0
    result = {"Empty room": f"{number} room", **finish_time(time)}
    return result

def init_time():
    start_time = time.time()
    tracemalloc.start()
    return start_time

def finish_time(start_time):
    end_time = time.time()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    process = psutil.Process()
    mem_info = process.memory_info()
    take_time = end_time - start_time
    return {"time" : f"{take_time:.6f} Second", "Current Memory Usage" : f"{current / 10**6} MB", 
            "Peak Memory Usage" : f"{peak / 10**6} MB", "RSS" : f"{mem_info.rss} bytes", 
            "VMS" : f"{mem_info.vms} bytes"}

def write_file_data(hotel):
    current_directory = os.getcwd()
    file_name = "room_data.txt"
    file_path = os.path.join(current_directory, file_name)
    
    all_room = hotel.inorder()
    with open(file_path, 'w') as f:
        f.write("All Rooms\n")
        for room in all_room:
            f.write(f"{room.room_number} {room.path}\n")
        if not all_room:  
            f.write("No room\n")