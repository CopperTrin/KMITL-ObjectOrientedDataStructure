
subset = []
def find_subset_k(k, n, arr, path):
    
    if k == sum(path):
        global subset
        if path not in subset:
            subset.append(path)
        
    if n == len(arr):
        return
    
    find_subset_k(k, n+1, arr, path + [arr[n]])
    find_subset_k(k, n+1, arr, path)
    return

def bubble_sort_by_len(l):
    for last in range(len(l)-1, 0, -1):
        swapped = False
        for i in range(last):
            if len(l[i]) > len(l[i+1]):
                l[i], l[i+1] = l[i+1], l[i]
                swapped = True
            elif len(l[i]) == len(l[i+1]):
                if l[i] > l[i+1]:
                    l[i], l[i+1] = l[i+1], l[i]
                    swapped = True
        if not swapped:
            break

def bubble_sort(l):
    for last in range(len(l)-1, 0, -1):
        swaped = False
        for i in range(last):
            if l[i] > l[i+1]:
                l[i], l[i+1] = l[i+1], l[i]
                swaped = True
        if not swaped: break
    
inp = (input("Enter Input : ")).split('/')
number_list = inp.pop().split()
number_list = [int(i) for i in number_list]
target_sum = int(inp.pop())
find_subset_k(target_sum, 0, number_list,[])
if len(subset) is 0:
    print("No Subset")
else:
    for i in subset: bubble_sort(i)
    bubble_sort_by_len(subset)
    for i in subset:
        print(i)

