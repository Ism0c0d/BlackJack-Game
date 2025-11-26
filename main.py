import random
from data import cards, logo

def add_card(big_list, small_list):
    """Pick a new card that is not already in big_list."""
    while True:
        picked_card = random.choice(list(cards.keys()))
        if picked_card not in big_list:     # avoid duplicates in this simple version
            big_list.append(picked_card)
            small_list.append(picked_card)
            value = cards[picked_card]
            return picked_card, value

def calculate_score(hand):
    """Return the best blackjack score for a hand, handling Aces as 11 or 1."""
    score = 0
    aces = 0

    for card in hand:
        value = cards[card]
        score += value
        # assume Ace has value 11 in your cards dict
        if value == 11:
            aces += 1

    # If over 21 and we have Aces counted as 11, turn them into 1 by subtracting 10
    while score > 21 and aces > 0:
        score -= 10
        aces -= 1

    return score

def user_play(big_list, small_list, score):
    more_than_21 = False
    while True:
        repeat = input("Would you like to pick another card (y for yes and n for no)?: ")
        if repeat.lower() == "y":
            picked_card, value = add_card(big_list, small_list)
            score = calculate_score(small_list)
            print(f"You have picked a {picked_card} with a value of {value}.")
            print(f"Your current score is: {score}")
            if score > 21:
                print("You are above 21. You lost!")
                more_than_21 = True
                return more_than_21, score
        else:
            # stand
            return more_than_21, score

def dealer_play(big_list, small_list, score):
    more_than_21 = False
    # Dealer hits until score >= 17
    while True:
        score = calculate_score(small_list)
        if score < 17:
            picked_card, value = add_card(big_list, small_list)
        else:
            break

    if score > 21:
        more_than_21 = True
    return more_than_21, score

def play_again(button):
    decision = input("Would you like to play again (y for yes and n for no)?: ")
    if decision.lower() == "n":
        print("Thank you for playing my game!")
        button = False
    return button

def comparison(player, opponent):
    if player > opponent:
        print("Congratulations, you won!")
    elif player < opponent:
        print("Sorry, you lost.")
    else:
        print("It is a draw!")

def game():
    print(logo)
    game_on = True
    while game_on:
        all_cards = []
        user_cards = []
        dealer_cards = []

        # Initial deal
        add_card(all_cards, user_cards)
        add_card(all_cards, user_cards)
        add_card(all_cards, dealer_cards)

        user_score = calculate_score(user_cards)
        dealer_score = calculate_score(dealer_cards)

        print(f"Your cards: {user_cards}, current score: {user_score}")
        print(f"The dealer's first card is: {dealer_cards[0]} with a value of {cards[dealer_cards[0]]}")

        user_more_than_21, user_score = user_play(all_cards, user_cards, user_score)

        if not user_more_than_21:
            dealer_more_than_21, dealer_score = dealer_play(all_cards, dealer_cards, dealer_score)
            print(f"Dealer's cards: {dealer_cards}")
            print(f"Dealer's score: {dealer_score}")
            if not dealer_more_than_21:
                comparison(user_score, dealer_score)
            else:
                print("Dealer went over 21. Congratulations, you won!")
            game_on = play_again(game_on)
        else:
            print("Sorry, you lost.")
            game_on = play_again(game_on)

game()
