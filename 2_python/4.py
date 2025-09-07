def hbd(age):
    base = int(age/2)
    base_age = 0
    if age % 2 == 1:
        base_age = 21
    else: base_age = 20
    return (f"saimai is just {base_age}, in base {base}!")

year = input("Enter year : ")

print(hbd(int(year)))