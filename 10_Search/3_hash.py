class Data:
    def __init__(self, key, value):
        self.key = key
        self.value = value

    def __str__(self):
        return "({0}, {1})".format(self.key, self.value)

class Hash:
    def __init__(self, size, max_collision):
        self.size = size
        self.max_collision = max_collision
        self.table = [None] * size
        self.full_message_shown = False

    #Hash from sum of all char ascii
    def hash_function(self, key):
        return sum(ord(char) for char in key) % self.size


    def insert(self, data):
        index = self.hash_function(data.key)
        #No collision
        if self.table[index] is None:
            self.table[index] = data
        #collision
        else:
            new_index = index
            for i in range(1, self.max_collision + 1):
                print(f"collision number {i} at {new_index}")
                new_index = (index + i * i) % self.size
                if self.table[new_index] is None:
                    self.table[new_index] = data
                    return
            print("Max of collisionChain")

    def display(self):
        for i in range(self.size):
            print(f"#{i + 1}\t{self.table[i]}")
        print("---------------------------")

    def insert_all(self, data_list):
        for data in data_list:
            if None not in self.table:
                if not self.full_message_shown:
                    print("This table is full !!!!!!")
                    self.full_message_shown = True
                return
            self.insert(data)
            self.display()

print(" ***** Fun with hashing *****")
input_data = input("Enter Input : ").split('/')
table_size, max_collision = map(int, input_data[0].split())
data_list = [Data(key, value) for key, value in (item.split() for item in input_data[1].split(','))]

hash_table = Hash(table_size, max_collision)
hash_table.insert_all(data_list)