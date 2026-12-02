import random
from Error import ActionError, DeckError

class Card:
    def __init__(self):
        self.cards = [(s,n) for s in range(2) for n in range(1,14)]
        random.shuffle(self.cards)

    def draw(self):
        if not self.cards:
            raise DeckError("남은 카드가 없습니다.")
        return self.cards.pop()

class Player:
    def __init__(self, cards):
        self.hand = [cards.draw(), cards.draw()]
        self.stop = False
 
    def act(self, choice, cards):
        if self.stop:
            raise ActionError("이미 스탑한 상태입니다.")

        if choice == "hit":
            self.hand.append(cards.draw())
        elif choice == "stand":
            self.stop = True
        else:
            raise ActionError("잘못된 선택입니다. 'hit' 또는 'stand'를 선택해야 합니다.")

            
