class Stack:
    def __init__(self, items=None):
        if items is None:
            self.items = []
        else:
            self.items = items
        self.size = len(self.items)  # Initialize size

    def push(self, i):
        self.items.append(i)
        self.size += 1

    def pop(self):
        self.size -= 1
        return self.items.pop()
    
    def peek(self):
        return self.items[-1]
    
    def is_empty(self):
        return self.items == []
    
    def remove(self, value):
        return self.items.remove(value)

print("******** Parking Lot ********")
# user_input = "4 1,3,2 depart 1"
user_input = input("Enter max of car,car in soi,operation : ")
commands = user_input.split(' ')
capacity = int(commands[0])
car_park = commands[1].split(',')
focus_command = [commands[2],commands[3]]


def manage_park_slot(capacity, car_park, focus_command):
    s = Stack()
    car_command = focus_command[0]
    car_no = focus_command[1]
    for car in car_park:
        if s.size < capacity and car != '0':
            s.push(car)
    if car_command == 'arrive':
        if s.size < capacity and car_no not in s.items:
            s.push(car_no)
            print(f"car {car_no} arrive! : Add Car {car_no}")
        elif s.size == capacity : print(f"car {car_no} cannot arrive : Soi Full")
        elif car_no in s.items: 
            print(f"car {car_no} already in soi")
    if car_command == 'depart':
        if s.is_empty(): print(f"car {car_no} cannot depart : Soi Empty")
        elif car_no not in s.items: print(f"car {car_no} cannot depart : Dont Have Car {car_no}")
        else:
            s.remove(car_no) 
            print(f"car {car_no} depart ! : Car {car_no} was remove")
    s.items = [ int(x) for x in s.items ]
    return  s.items

print(manage_park_slot(capacity, car_park, focus_command))
