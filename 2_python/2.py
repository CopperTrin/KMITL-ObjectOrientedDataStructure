def weirdSubtract(n,k):
    n = str(n)
    k = str(k)
    round_count = 1
    while round_count <= int(k):
        if n == '0':
            break
        elif '0' == n[-1]:
            n = n[:-1]
            round_count+=1
        else:
            n = int(n) - 1
            n = str(n)
            round_count+=1
        return n


n,s = input("Enter num and sub : ").split()
print(weirdSubtract(int(n),int(s)))

