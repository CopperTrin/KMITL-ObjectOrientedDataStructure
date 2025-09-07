class Hash:
    def __init__(self, size, max_collision):
        self.size = size
        self.max_collision = max_collision
        self.table = [None] * size
        self.insert_sequence = []

    # Hash from sum of all char ascii
    def hash_function(self, value):
        return value % self.size

    def insert(self, data, threshold):
        index = self.hash_function(data)
        # No collision
        if self.table[index] is None:
            self.table[index] = data
            self.insert_sequence.append(data)
            if self.calculate_load_factor(threshold):
                print("****** Data over threshold - Rehash !!! ******")
                self.rehash()
        # Collision
        else:
            new_index = index
            for i in range(1, self.max_collision + 1):
                print(f"collision number {i} at {new_index}")
                if i == self.max_collision:
                    print("****** Max collision - Rehash !!! ******")
                    self.rehash()
                    self.insert(data, threshold)
                    return
                new_index = (index + i * i) % self.size
                if self.table[new_index] is None:
                    self.table[new_index] = data
                    self.insert_sequence.append(data)
                    if self.calculate_load_factor(threshold):
                        print("****** Data over threshold - Rehash !!! ******")
                        self.rehash()
                    return

    def display(self):
        for i in range(self.size):
            print(f"#{i + 1}\t{self.table[i]}")
        print("----------------------------------------")

    def insert_all(self, data_list, threshold):
        for data in data_list:
            print(f"Add : {data}")
            self.insert(data, threshold)
            self.display()

    def calculate_load_factor(self, threshold):
        load_factor = (self.size - self.table.count(None)) / self.size
        return load_factor * 100 > threshold

    def rehash(self):
        new_size = self.next_prime(self.size * 2)
        self.size = new_size
        self.table = [None] * new_size
        temp_sequence = self.insert_sequence.copy()
        self.insert_sequence.clear()
        for data in temp_sequence:
            self.insert(data, 100)

    def next_prime(self, n):
        def is_prime(num):
            if num < 2:
                return False
            for i in range(2, int(num**0.5) + 1):
                if num % i == 0:
                    return False
            return True
        candidate = n + 1
        while not is_prime(candidate):
            candidate += 1
        return candidate

print(" ***** Rehashing *****")
input_data = input("Enter Input : ").split('/')
# input_data = ("7 6 70/13 15 6 24 23").split('/')
table_size, max_collision, rehash_threshold = map(int, input_data[0].split())
data_list = [int(i) for i in input_data[1].split()]

hash_table = Hash(table_size, max_collision)
print("Initial Table :")
hash_table.display()
hash_table.insert_all(data_list, rehash_threshold)