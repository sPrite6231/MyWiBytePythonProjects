import random
#Writing X for 10 will keep every card one character
cards = ['2', '3', '4', '5', '6', '7', '8', '9', 'X', 'J', 'Q', 'K', 'A']
#C = clubs, D = diamonds, H = hearts, S = spades
suits = ['C', 'D', 'H', 'S']

deck_of_cards = []
for kk in range(len(suits)):
    for jj in range(len(cards)):
        deck_of_cards.append(suits[kk]+cards[jj])

def even_odd_swap(x):
    if len(x)%2 !=0:
        x = x + ''

    even_letters = x[0::2]
    odd_letters = x[1::2]
    s = ''

    for i in range(len(even_letters)):
        s = s+odd_letters[i]
        s = s+even_letters[i]
    return s

def swap_middle(x):
    if len(x)%2 !=0:
        x = x + ''
    first_half= x[0:int(len(x)/2):1]
    second_half= x[int(len(x)/2)::1]
    s = ''
    s = s + second_half
    s = s + first_half
    return s

def reverse(x):
    s= x[::-1]
    return s

def even_odd_swap_mid_rev(x):
    s = even_odd_swap(x)
    s_swap = swap_middle(x)
    s = reverse(s_swap)
    return s

x = deck_of_cards
x_even_odd_mid_rev = even_odd_swap_mid_rev(x)
print(x_even_odd_mid_rev)

