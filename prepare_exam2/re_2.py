'''

Testcase student: #1/10
Enter digits : 1 2 7
Output : [1, 2, 7, 12, 17, 21, 27, 71, 72, 127, 172, 217, 271, 712, 721]

Testcase student: #2/10
Enter digits : nct dream
Invalid input

Testcase student: #3/10
Enter digits : 0 0 7
Output : [0, 7, 70, 700]

Testcase student: #4/10
Enter digits : 7 8 9
Output : [7, 8, 9, 78, 79, 87, 89, 97, 98, 789, 798, 879, 897, 978, 987]

Testcase student: #5/10
Enter digits : 2 0 2 4
Output : [0, 2, 4, 20, 22, 24, 40, 42, 202, 204, 220, 224, 240, 242, 402, 420, 422, 2024, 2042, 2204, 2240, 2402, 2420, 4022, 4202, 4220]

Testcase student: #6/10
Enter digits : 8 8 8 0 1
Output : [0, 1, 8, 10, 18, 80, 81, 88, 108, 180, 188, 801, 808, 810, 818, 880, 881, 888, 1088, 1808, 1880, 1888, 8018, 8081, 8088, 8108, 8180, 8188, 8801, 8808, 8810, 8818, 8880, 8881, 10888, 18088, 18808, 18880, 80188, 80818, 80881, 81088, 81808, 81880, 88018, 88081, 88108, 88180, 88801, 88810]

Testcase student: #7/10
Enter digits : 2 3 5 6
Output : [2, 3, 5, 6, 23, 25, 26, 32, 35, 36, 52, 53, 56, 62, 63, 65, 235, 236, 253, 256, 263, 265, 325, 326, 352, 356, 362, 365, 523, 526, 532, 536, 562, 563, 623, 625, 632, 635, 652, 653, 2356, 2365, 2536, 2563, 2635, 2653, 3256, 3265, 3526, 3562, 3625, 3652, 5236, 5263, 5326, 5362, 5623, 5632, 6235, 6253, 6325, 6352, 6523, 6532]


'''
def generate_combination(seq:list, s:str, answer:list):
    if len(seq) == 0:
        return
    for i in range(len(seq)):
        s+=seq[i]
        answer.append(s)
        generate_combination(seq[:i]+seq[i+1:], s, answer)
        s=s[:-1]

inp = input("Enter digits : ")
ans = []
generate_combination(inp.split(), "", ans)

print(sorted(list(set(sorted([int(i) for i in ans])))))
