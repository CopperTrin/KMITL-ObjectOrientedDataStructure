inp = input('Enter Input : ').split()

d = {}

for i in inp:
    for j in i:
        if j.isalpha(): d[i] = ord(j)
d_list = list(d.items())
print(d_list)
for last in range(len(d_list)-1, 0, -1):
    swaped = False
    for i in range(last):
        if d_list[i][1] > d_list[i+1][1]:
            d_list[i], d_list[i+1] = d_list[i+1], d_list[i]
            swaped = True
    if not swaped: break

d_list = [i[0] for i in d_list]
print(" ".join(d_list))