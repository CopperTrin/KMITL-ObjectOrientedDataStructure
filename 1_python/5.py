all_bid = input("Enter All Bid : ")

all_bid_list = all_bid.split()
int_all_bid_list = [eval(i) for i in all_bid_list]
if len(all_bid_list) <= 1: print("not enough bidder")
int_all_bid_list.sort()
highest_bid_count = 0
for bid in int_all_bid_list:
    if bid == int_all_bid_list[-1]: highest_bid_count+=1

if highest_bid_count > 1:
    print("error : have more than one highest bid")
else:
    winner_bid = int_all_bid_list[-1]
    winner_pay_price = int_all_bid_list[-2]
    print(f"winner bid is {winner_bid} need to pay {winner_pay_price}")