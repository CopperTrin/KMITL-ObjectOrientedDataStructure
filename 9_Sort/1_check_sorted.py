inp = input("Enter Input : ").split()
inp = [int(itr) for itr in inp]

def check_sorted(num_list):
    is_sorted = True
    for i in range(len(num_list)-1): 
        if num_list[i] > num_list[i+1]: 
            is_sorted = False
            break
    if(is_sorted):return("Yes")
    else: return("No")

print(check_sorted(inp))