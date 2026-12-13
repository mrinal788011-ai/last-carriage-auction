"""Dispatch a night train through five sealed-bid freight sales."""
import random

FREIGHT = [("glass pears", 3), ("clockwork starlings", 5),
           ("blue porcelain", 4), ("rain atlases", 6), ("opera masks", 7)]


def main():
    lots = FREIGHT.copy()
    random.shuffle(lots)
    cash = rival_cash = 18
    score = rival_score = 0
    print("LAST CARRIAGE AUCTION | Five lots before the midnight train.")
    print("Bid whole coins or pass with 0. Highest bid pays. Ties stay on the platform.")
    for turn, (name, value) in enumerate(lots):
        # The broker reserves enough cash to keep bidding at later stations.
        budget = rival_cash / (len(lots) - turn)
        offer = min(rival_cash, max(1, round(budget * value / 5) + random.randint(-1, 1)))
        print(f"\nLot {turn + 1}: {name} ({value} prestige). Purses: you {cash}, broker {rival_cash}.")
        while True:
            raw = input("Your sealed bid (or quit) > ").strip().lower()
            if raw == "quit":
                return
            try:
                bid = int(raw)
            except ValueError:
                bid = -1
            if 0 <= bid <= cash:
                break
            print(f"Enter a whole number from 0 to {cash}.")
        print("Broker reveals", offer)
        if bid > offer:
            cash -= bid
            score += value
            print("Loaded into your carriage.")
        elif offer > bid:
            rival_cash -= offer
            rival_score += value
            print("The broker takes the lot.")
        else:
            print("Tied bids. The porter wheels the lot away.")
        print(f"Prestige: you {score}, broker {rival_score}.")
    if score == rival_score:
        print("Joint dispatch. Both names go on the ticket.")
    elif score > rival_score:
        print("First carriage! Your collection headlines the exhibition.")
    else:
        print("Second carriage. The broker headlines the exhibition.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("Station closed.")
