# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary

bidders = {}
should_continue = True

while should_continue:
    name = input("What is your name?")
    bids = int(input("What is your bid number? $"))
    bidders[name] = bids
    more_bidders = input("Are there any other bidders? 'yes' or 'no':").lower()

    if more_bidders == "yes":
        print("\n" * 100)
    elif more_bidders == "no":
        print("\n" * 100)
        should_continue = False

def find_winner(bidder):
    highest_bid = 0
    winner = " "

    for bidder_name in bidder:
        bid_amount = bidder[bidder_name]

        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder_name
    print(f"The winner is {winner} with a bid amount of  ${highest_bid}")

find_winner(bidders)



