import random as r
dealer = []
player = []
def winChecker():
    global player, dealer
    if sum(dealer) > 21:
        print(f'Player({sum(player)}) Wins. Dealer({sum(dealer)}) Losses.')
        quit()
    elif sum(player) > 21:
        print(f'Dealer({sum(dealer)}) Wins. Player({sum(player)}) Losses.')
        quit()
        
def play(player, dealer):
    if len(player) == 0 and len(dealer) == 0:
        player.append(r.randint(1,13))
        dealer.append(r.randint(1,13))
    myvar = input(f"Player:{sum(player)}, Dealer:{sum(dealer)} Stand or Hit?")
    if myvar.lower() == 'hit':
        hit(player)
        stand(player, dealer, False)
        play(player, dealer)
    elif myvar.lower() == 'stand':
        stand(player, dealer, True)
        play(player, dealer)
    else:
        print(f"{myvar} is not a valid function.")

def hit(deck):
    global dealer, player
    deck.append(r.randint(1,13))
    winChecker()

def stand(player, dealer, plstand):
    if sum(dealer) < 17:    
        hit(dealer)
        stand(player, dealer, False)
    elif sum(dealer) < 21 and sum(player) < 21 and plstand == True:
        if sum(dealer) > sum(player):
            print(f'Dealer({sum(dealer)}) Wins. Player({sum(player)}) Losses.')
            quit()
        elif sum(player) > sum(dealer):
            print(f'Player({sum(player)}) Wins. Dealer({sum(dealer)}) Losses.')
            quit()
        elif sum(player) == sum(dealer):
            print(f"Draw: Player:{sum(player)} Dealer:{sum(dealer)}")
    winChecker()
    

def main():
    global dealer, player
    play(player, dealer)

if __name__ == "__main__": main()