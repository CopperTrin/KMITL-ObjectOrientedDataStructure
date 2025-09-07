symbol = 'CDHS'
num = '23456789TJQKA'

def score_symbol(card):
    return (symbol.index(card[0]) + 1) * 100 + num.index(card[1])

def score_number(card):
    return (num.index(card[1]) + 1) * 100 + symbol.index(card[0])

def insertion_sort(l, score_func):
    for i in range(1, len(l)):
        iEle = l[i]
        iScore = score_func(l[i])
        for j in range(i, -1, -1):
            if j > 0 and score_func(l[j-1]) > iScore:
                l[j] = l[j-1]
            else:
                l[j] = iEle
                break

def validate_card(l):
    result = []
    seen = set()
    for card in l:
        if card[0] not in symbol or card[1] not in num or len(card) != 2:
            print(f"Error: {card} is an invalid card")
        elif card in seen:
            print(f"Error: Duplicate card found - {card}")
        else:
            seen.add(card)
            result.append(card)
    return result

print("Have fun with sort card")
inp = input("Enter Input: ").split('/')
sort_type = inp.pop()
card_list = inp.pop().split(',')

if len(card_list) == 1 and card_list[0] == '':
    print("No valid cards to sort.")
else:
    card_list = validate_card(card_list)

    if len(card_list) == 0:
        print("No valid cards to sort.")
    else:
        if sort_type == 'symbol':
            insertion_sort(card_list, score_symbol)
        else:
            insertion_sort(card_list, score_number)

        print(f'Sorted cards : {" ".join(card_list)}')