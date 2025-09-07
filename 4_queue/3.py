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

user_input = input("Enter String and Code : ")
user_input = list(user_input.split(','))
message = user_input[0].replace(" ", "")
encode_ascii = user_input[1]

def shift_char(c, shift):
    if c.islower():
        return chr((ord(c) - ord('a') + shift) % 26 + ord('a'))
    elif c.isupper():
        return chr((ord(c) - ord('A') + shift) % 26 + ord('A'))
    else:
        return c

def encode(message, encode_ascii):
    result = Queue()
    for i in range(len(message)):
        encode_index = i % len(encode_ascii)
        shift = int(encode_ascii[encode_index])
        encoded_char = shift_char(message[i], shift)
        result.enQueue(encoded_char)
    return result.items

def decode(encoded_message, encode_ascii):
    result = Queue()
    for i in range(len(encoded_message)):
        encode_index = i % len(encode_ascii) #ถ้าเกินให้วนกลับมา
        shift = -int(encode_ascii[encode_index])
        decoded_char = shift_char(encoded_message[i], shift)
        result.enQueue(decoded_char)
    return result.items

encoded_message = encode(message, encode_ascii)
decoded_message = decode(encoded_message, encode_ascii)

print("Encode message is : ", encoded_message)
print("Decode message is : ", decoded_message)
