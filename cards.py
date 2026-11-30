import random

def create_deck():
    deck = []
    shapes = ["H", "D", "S", "C"]
    for shape in shapes:
        for i in range(1, 14):
            if i == 11:
                deck.append((10, "J"))
            elif i == 12:
                deck.append((10, "Q"))
            elif i == 13:
                deck.append((10, "K"))
            elif i == 1:
                deck.append((11, "A"))
            else:
                deck.append((i, shape))
    for _ in range(1000):
        i = random.randint(0, 51)
        j = random.randint(0,51)
        deck[i], deck[j] = deck[j], deck[i]
    return deck

def deal_cards(deck):
    deal_card = []
    card1 = deck.pop()
    deal_card.append(card1)
    card2 = deck.pop()
    deal_card.append(card2)
    return deal_card

def calculate(deal_card):
    numbers = [d for d in deal_card]
    total = 0
    for num in numbers:
        total += num[0]
    for i in deal_card:
        if i[1] == "A":
            if total > 21:
                total -= 10
    return total

def player_turn(deal_card, total, deck):
    escape = False
    while not escape:
        print(f"Your hand: {[deal[0] for deal in deal_card]} | Total: {total}")
        choose = input("Draw or stand? [d/s]: ").lower()
        if choose == "s":
            escape = True
        if choose == "d":
            card = deck.pop()
            deal_card.append(card)
            total = calculate(deal_card)
            if total > 21:
                return None
            if total == 21:
                return total
            print(f"You drew: {card[0]}") 
    return total

def computer_turn(deal_card, total, deck):
    print("Computer's turn")
    print(f"Computer hand: {[deal[0] for deal in deal_card]} | Total: {total}")
    while total <= 17:
        card = deck.pop()
        deal_card.append(card)
        total = calculate(deal_card)
        print(f"Computer drew: {card[1] if card[1] == "A" else card[0]}")
        print(f"Computer hand:{[deal[0] for deal in deal_card]} | Total: {total}")
        if total > 21:
            print("21>")
            return None
    return total

def game():
    print("=== Blackjack ===")
    deck = create_deck()
    player_hand = deal_cards(deck)
    computer_hand = deal_cards(deck)
    player_total = calculate(player_hand)
    computer_total = calculate(computer_hand)
    player = player_turn(player_hand, player_total, deck)
    computer = computer_turn(computer_hand, computer_total, deck)
    if not player:
        return "Computer is win!!!"
    computer = computer_turn(deal_card, total, deck)
    if not computer:
        return "You win"
    if computer > player:
        print(f"Final score: You {player} | Computer {computer}")
        return "Computer win!"
    if computer < player:
        print(f"Final score: You {player} | Computer {computer}")
        return "You win!"
    else:
        print(f"Final score: You {player} | Computer {computer}")
        return "Draw"

print(game())