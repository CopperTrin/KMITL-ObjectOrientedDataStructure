print("*** Fun with Drawing ***")
input = int(input("Enter input : "))
second_half_max_row = input*2-2
#----Fist-Half------------------------
for row in range(input):
    #-----First-Pyramid---------------
    for col in range(input-row-1):
        print(".", end="")
    print("*", end="")
    for col in range(row*2-1):
        print("+",end="")
    if row != 0:print("*", end="")
    #---------------------------------
    for col in range((input-row-1)*2-1):
        print(".", end="")
    #-----Second-Pyramid---------------
    if(row != input-1):print("*", end="")
    for col in range(row*2-1):
        print("+",end="")
    if row != 0:print("*", end="")
    for col in range(input-row-1):
        print(".", end="")
    print("")
    #---------------------------------

#----Second-Half----------------------
for row in range(second_half_max_row):
    #-----First-Pyramid---------------
    for col in range(row+1):
        print(".", end="")
    print("*", end="")
    for col in range((second_half_max_row-row-1)*2-1):
        print("+", end="")
    if row != second_half_max_row-1:print("*", end="")
    for col in range(row+1):
        print(".", end="")
    print("")