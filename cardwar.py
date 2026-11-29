import random
import time
#Writing X for 10 will keep every card one character
cards = ['2', '3', '4', '5', '6', '7', '8', '9', 'X', 'J', 'Q', 'K', 'A']
#C = clubs, D = diamonds, H = hearts, S = spades
suits = ['C', 'D', 'H', 'S']

deck_of_cards = []
for kk in range(len(suits)):
    for jj in range(len(cards)):
        deck_of_cards.append(suits[kk]+cards[jj])

for kk in range(len(deck_of_cards)):
    print(deck_of_cards[kk], end = '')
print()
print()
random.shuffle(deck_of_cards)
for kk in range(len(deck_of_cards)):
    print(deck_of_cards[kk], end = '')
print()
done = False
while not done:
    pc_toss = random.choice(deck_of_cards[0:26:1])
    cc_toss = random.choice(deck_of_cards[26::1])

    if cards.index(pc_toss[1])>cards.index(cc_toss[1]):
        print("Player(you) wins the toss! You will start first...")
        done = True
    elif cards.index(pc_toss[1])<cards.index(cc_toss[1]):
        print("Computer wins the toss! It will start first...")
        done = True
        
player_cards = deck_of_cards[0:26:1]
computer_cards = deck_of_cards[26:52:1]
table_cards = []

move_complete = False
game_complete = False
moves_played = 0

while not game_complete:
    move_complete = False
    table_cards.clear()
    while not move_complete:
        card_p = player_cards.pop(0)
        card_c = computer_cards.pop(0)
        print("Player card is ", card_p)
        print("Computer card is ", card_c)
        table_cards.append(card_p)
        table_cards.append(card_c)
        if cards.index(card_p[1]) > cards.index(card_c[1]):
            print("Player wins!")
            time.sleep(1)
            player_cards.extend(table_cards)
            table_cards.clear()
            move_complete=True
            moves_played = moves_played + 1
        elif cards.index(card_p[1]) < cards.index(card_c[1]):
            print("Computer wins!")
            time.sleep(1)
            computer_cards.extend(table_cards)
            table_cards.clear()
            move_complete = True
            moves_played = moves_played + 1
        else:
            print("WAR begins!")
            if len(player_cards)<4 or len(computer_cards)<4:
                move_complete = True
                game_complete = True
            else:
                table_cards.extend(player_cards[0:3])
                table_cards.extend(computer_cards[0:3])
                del player_cards[0:3]
                del computer_cards[0:3]
        if moves_played==10:
            game_complete = True
            print()
            print("Game Over!")
            print()
if len(player_cards)>len(computer_cards):
    print("Player wins!")
elif len(computer_cards)>len(player_cards):
    print("Computer wins!")
else:
    print("Both player and computer have the same amount of cards. The game has ended in a tie.")
