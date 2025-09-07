inp = input("Enter Input : ").split('/')
items = [int(i) for i in inp[0].split()]
have_box = int(inp[1])

weight_box = max(items)
while True:
    temp = weight_box
    box_count = 1
    for item in items:
        if temp >= item:
            temp -= item
        elif temp < item:
            box_count += 1
            temp = weight_box
            temp -= item
    if box_count == have_box:
        break
    else :
        weight_box += 1

print(f"Minimum weigth for {have_box} box(es) = {weight_box}")


