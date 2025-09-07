def perm(digits, cur_perm, result):
    if cur_perm and int(cur_perm) not in  result:
        result.append(int(cur_perm))

    for i in range(len(digits)):
        new_digits = digits[:i] + digits[i+1:] 
        new_perm = cur_perm + digits[i]
        perm(new_digits, new_perm, result)

user_input = input("Enter digits : ").split()
result = []
perm(user_input, "", result)
print("Output :", (result))