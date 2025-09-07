def first_greater_value(num,l):
    have_greater = False
    for i in l:
        if i > num: have_greater = True
    if not have_greater: return "No First Greater Value"
    while True:
        num += 1
        if num in l: return num

inp = input("Enter Input : ").split("/")
l = [int(i) for i in inp[0].split()]
s = [int(i) for i in inp[1].split()]
for i in s:
    print(first_greater_value(i,l))