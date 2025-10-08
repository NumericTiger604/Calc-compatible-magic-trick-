from random import randint

# ---- SETUP ----
ccount = 21  # number of cards in play
loops = 3    # rounds of the trick

# Create full deck
faces = {1: "A", 11: "J", 12: "Q", 13: "K"}
suits = ["♣", "♠", "♥", "♦"]
deck = []

for suit in suits:
    for number in range(1, 14):
        face = faces.get(number, str(number))
        deck.append(face + suit)

# Shuffle deck using pop
inplay = []
while len(inplay) < ccount:
    i = randint(0, len(deck) - 1)
    inplay.append(deck.pop(i))

piles = [[], [], []]
userscard = (ccount + 1) // 2 - 1  # position of user's card

print("Think of a card from the list below (don't tell me):")
for i in range(len(inplay)):
    print(f"{inplay[i]:<4}", end=" ")
    if (i + 1) % 7 == 0:
        print()

# Wait for user to press [EXE]
input("\nPress [EXE] when ready...")

# ---- MAIN TRICK LOOP ----
for loopcount in range(loops):
    # Clear piles
    for i in range(3):
        piles[i] = []

    # Deal cards into piles
    for i in range(ccount):
        piles[i % 3].append(inplay[i])

    # Show piles in table format
    print(f"\nRound {loopcount+1}")
    print("Lap |  1   |  2   |  3")
    print("-" * 24)
    for lap in range(len(piles[0])):
        print(f"{lap+1:<3} | {piles[0][lap]:<4} | {piles[1][lap]:<4} | {piles[2][lap]:<4}")

    # Ask which pile
    while True:
        try:
            pile = int(input("Which pile is your card in (1, 2, or 3)? "))
            if 1 <= pile <= 3:
                break
        except:
            pass
        print("Please enter 1, 2, or 3.")

    # Reorder piles
    order = [0, 1, 2]
    order.remove(pile - 1)
    order.insert(1, pile - 1)
    inplay = piles[order[0]] + piles[order[1]] + piles[order[2]]

# ---- REVEAL CARD ----
print("\nI know your card...")
print("Your card is:", inplay[userscard])
print("\n✨ Magic Trick Complete!")
input("Press [EXE] to finish.")
