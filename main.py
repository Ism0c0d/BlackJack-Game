import random
from data import cards, logo

def add_card(big_list,small_list,score):
    while True:
        picked_card = random.choice(list(cards.keys()))
        if picked_card not in big_list:
            big_list.append(picked_card)
            small_list.append(picked_card)
            value = cards[picked_card]
            score += value
            return picked_card, value, score

def user_play(big_list,small_list,score):
    more_than_21 = False
    while True:
        repeat = input("Would you like to pick another card (y for yes and n for no)?: ")
        if repeat.lower() == "y":
            picked_card, value, score = add_card(big_list,small_list,score)
            print(f"You have picked a {picked_card} with a value of {value}.")
            print(f"Your current score is: {score}")
            if score > 21:
                print("You are above 21. You lost!")
                more_than_21 = True
                return more_than_21, score
        else:
            return more_than_21, score

def dealer_play(big_list,small_list,score):
    more_than_21 = False
    while score < 17:
        picked_card, value, score = add_card(big_list, small_list, score)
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
        user_score = 0
        dealer_score = 0
        picked_card, value, user_score = add_card(all_cards,user_cards,user_score)
        picked_card, value, user_score = add_card(all_cards, user_cards, user_score)
        print(f"Your cards: {user_cards}, current score: {user_score}")
        picked_card, value, dealer_score = add_card(all_cards, dealer_cards, dealer_score)
        print(f"The dealers first card is: {picked_card} with a value of {value}")
        user_more_than_21, user_score = user_play(all_cards,user_cards,user_score)
        if not user_more_than_21:
            dealer_more_than_21, dealer_score = dealer_play(all_cards,dealer_cards, dealer_score)
            if not dealer_more_than_21:
                print(f"Dealer's cards: {dealer_cards}")
                print(f"Dealer's score: {dealer_score}")
                comparison(user_score,dealer_score)
                game_on = play_again(game_on)
            else:
                print("Congratulations, you won!")
                game_on = play_again(game_on)
        else:
            print("Sorry, you lost.")
            game_on = play_again(game_on)


game()


