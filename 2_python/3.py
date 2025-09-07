print("*** Odd Even ***")
user_input = input("Enter Input : ")
user_input_list = user_input.split(",")

if user_input_list[0] == "S":
    result = ""
    if user_input_list[2]=="Odd":
        for i in range(len(user_input_list[1])):
            if (i+1) % 2 == 1: result += user_input_list[1][i]
    elif user_input_list[2]=="Even":
        for i in range(len(user_input_list[1])):
            if (i+1) % 2 == 0: result += user_input_list[1][i]
    print(result)

if user_input_list[0] == "L":
    user_input_list[1] = user_input_list[1].split(" ")
    result = list()
    if user_input_list[2]=="Odd":
        for i in range(len(user_input_list[1])):
            if (i+1) % 2 == 1: result.append(user_input_list[1][i])
    elif user_input_list[2]=="Even":
        for i in range(len(user_input_list[1])):
            if (i+1) % 2 == 0: result.append(user_input_list[1][i])
    print(result)
