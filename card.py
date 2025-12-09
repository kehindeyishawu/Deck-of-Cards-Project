class Card:
    def __init__(self, suit, value):
        self.suit = suit
        self.value = value
    
    def __repr__(self):
        # "A of Clubs", "J of Diamonds"
        return f"{self.value} of {self.suit}"


class Deck:
    def __init__ (self):
        allowed_suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
        allowed_values = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
        self.cards = [ Card(suit, value) for suit in allowed_suits for value in allowed_values ]

    def count (self):
        return len(self.cards)

    def __repr__(self):
        return f"Deck of {self.count()} cards"

    def _deal (self, num):
        count = len(self.cards)
        actual = min([count, num])
        if actual == 0:
            raise ValueError("All cards have been dealt")
        dealt_cards = self.cards[-actual:]
        self.cards = self.cards[:-actual]
        return dealt_cards
    
    def shuffle (self):
        import random
        if len(self.cards) < 52:
            raise ValueError("Only full decks can be shuffled")
        random.shuffle(self.cards)
        return self
    
    def deal_card (self):
        return self._deal(1)[0]
    
    def deal_hand (self, hand_size):
        return self._deal(hand_size)

print(Card("Hearts", 5))
print(Deck().cards)