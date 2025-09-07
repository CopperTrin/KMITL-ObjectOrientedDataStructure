# inp = input("Enter list  of numbers: ").split()
inp = ("0 0 0 1 1 2 2 2 2 5 5 9 9 9 9 9").split()


num_dict = {}

for i in inp:

    if i not in num_dict : num_dict[i] = 1
    elif num_dict[i]: num_dict[i] += 1

num_list = list(num_dict.items())

print(num_list)
for last in range(len(num_list)-1, 0, -1):
    swaped = False
    for i in range(last):
        if num_list[i][1] < num_list[i+1][1]:
            num_list[i], num_list[i+1] = num_list[i+1], num_list[i]
            swaped = True
    if not swaped: break

for i in num_list:
    print(f"number {i[0]}, total: {i[1]}")