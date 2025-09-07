def permutation(focus_index=0):
    if focus_index == len(number_list):
        result.append(temp_arr.copy())
        return
    
    for i in range(len(temp_arr) + 1):
        temp_arr.insert(i, number_list[focus_index])
        permutation(focus_index + 1)
        temp_arr.pop(i)

print("*** Fun with permute ***")
number = input("input : ")
number_list = list(map(int, number.split(',')))
print(f"Original Cofllection:  {number_list}")
print("Collection of distinct numbers:")
temp_arr = []
result = []

permutation()
print(f" {result}")
