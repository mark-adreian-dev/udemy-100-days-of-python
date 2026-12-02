from art import logo, hammer

print(logo)
print("Welcome to the secret auction program.")

is_bidding = True
bidders = {}

while is_bidding:

    name = input("What is your name? ")
    bid = int(input("What is your bid? $"))

    bidders[name] = bid

    is_other_bidders = input("Are they any other bidders? Type 'yes' or 'no'. ")
    if is_other_bidders == 'yes':
        print("\n"*100)
    if is_other_bidders == "no":
        is_bidding = False

max_bidder_name = ""
max_bidder_price = 0
for bidder_name, bid_price in bidders.items():
    if bid_price > max_bidder_price:
        max_bidder_name = bidder_name
        max_bidder_price = bid_price

print(hammer) 
print(f"The winner is {max_bidder_name} with a bid of ${max_bidder_price}")


