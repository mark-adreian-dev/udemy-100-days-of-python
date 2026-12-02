from art import logo
import random

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
card_deck = cards

def deal_card():
    picked_card = random.choice(card_deck)

    for card in card_deck:
        if card == picked_card:
            card_deck.remove(card)
    return picked_card

def reset_deck():
    global card_deck
    card_deck = cards.copy()

def display_final_card(player_card_deck, computer_card_deck):
    print(f"\tYour final hand: {player_card_deck}, final score: {sum(player_card_deck)}")
    print(f"\tComputer's final hand: {computer_card_deck}, final score: {sum(computer_card_deck)}")

def display_picked_card(player_card_deck, computer_card_deck):
    print(f"\tYour cards: {player_card_deck}, current score: {sum(player_card_deck)}")
    print(f"\tComputer's first card: {computer_card_deck[0]}")

def compute_card_total(player_card_deck, computer_card_deck):
    player_card_total = sum(player_card_deck)
    computer_card_total = sum(computer_card_deck)
    return {
        "player_score": player_card_total,
        "computer_score": computer_card_total
    }

def player_wins(player_card_deck, computer_card_deck):
    print("\n" * 2)
    print("*" * 36)
    print("*" * 13 + " You win  " + "*" * 13)
    print("*" * 36)
    display_final_card(player_card_deck, computer_card_deck)

def player_lose(player_card_deck, computer_card_deck):
    print("\n" * 2)
    print("*" * 35)
    print("*" * 12 + " You lose  " + "*" * 12)
    print("*" * 35)
    display_final_card(player_card_deck, computer_card_deck)

def draw(player_card_deck, computer_card_deck):
    print("\n" * 2)
    print("*" * 34)
    print("*" * 13 + "  Draw  " + "*" * 13)
    print("*" * 34)
    display_final_card(player_card_deck, computer_card_deck)

def blackjack():
    print(logo)
    player_cards = [deal_card(), deal_card()]
    computer_cards = [deal_card(), deal_card()]
    is_playing = True

    while is_playing:
        display_picked_card(player_cards, computer_cards)
        card_total = compute_card_total(player_cards, computer_cards)

        player_score = card_total["player_score"]
        computer_score = card_total["computer_score"]

        if player_score == computer_score:
            draw(player_cards, computer_cards)
            is_playing = False

        elif player_score > 21:
            player_lose(player_cards, computer_cards)
            is_playing = False

        else:
            is_drawing_card = input("Type 'y' to get another card, type 'n' to pass: ").lower()

            if is_drawing_card == "y":
                player_cards.append(deal_card())

            elif is_drawing_card == "n":
                while computer_score < 17:
                    computer_cards.append(deal_card())
                    card_total = compute_card_total(player_cards, computer_cards)
                    computer_score = card_total["computer_score"]

                player_score = card_total["player_score"]

                if computer_score > 21 or player_score > computer_score:
                    player_wins(player_cards, computer_cards)

                elif player_score == computer_score:
                    draw(player_cards, computer_cards)

                else:
                    player_lose(player_cards, computer_cards)

                is_playing = False

    is_next_round = input("\n\nPlay another game? (y/n): ").lower()
    if is_next_round == "y":
        print("\n" * 100)
        reset_deck()
        blackjack()

    else:
        print("Blackjack stopped, Let's play again soon!")

blackjack()