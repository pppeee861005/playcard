#練習手打pt_card.py
#匯入必要的模組
import random

class Card:
    """
    代表一張撲克牌。

    屬性:
      suit: 整數 1-4 (花色)
      rank: 整數 1-13 (數字)
    """

    # 花色名稱列表：索引 1=梅花, 2=方塊, 3=紅心, 4=黑桃
    suit_names = [None, "Clubs", "Diamonds", "Hearts", "Spades"]
    # 數字名稱列表：索引 1=A, 2-10=數字, 11=J, 12=Q, 13=K
    rank_names = [None, "Ace", "2", "3", "4", "5", "6", "7",
              "8", "9", "10", "Jack", "Queen", "King"]

    def __init__(self, suit=1, rank=2):
        """初始化一張牌。
        suit: 花色 (1-4)，預設為梅花
        rank: 數字 (1-13)，預設為2
        """
        self.suit = suit
        self.rank = rank

    def __str__(self):
        """回傳牌的字串表示，例如 'Ace of Spades'。"""
        return '%s of %s' % (Card.rank_names[self.rank],
                             Card.suit_names[self.suit])

    def __lt__(self, other):
        """比較兩張牌的大小，先比花色再比數字。
        回傳: 布林值
        """
        t1 = self.suit, self.rank
        t2 = other.suit, other.rank
        return t1 < t2

class Deck:
    """
    代表一副撲克牌。
    """
    def __init__(self):
        """初始化一副撲克牌。"""
        self.cards = []
        for suit in range(1, 5):
            for rank in range(1, 14):
                card = Card(suit, rank)
                self.cards.append(card)

    def __str__(self):
        """回傳一副撲克牌的字串表示。每張牌一行。"""
        res = []
        for card in self.cards:
            res.append(str(card))
        return '\n'.join(res)

    def add_card(self, card):
        """將一張牌加入牌組。
        card: Card 物件
        """
        self.cards.append(card)

    def remove_card(self, card):
        """從牌組中移除指定的牌，如果不存在則引發例外。
        card: Card 物件
        """
        self.cards.remove(card)

    def shuffle(self):
        """洗牌。"""
        random.shuffle(self.cards)

    def pop_card(self, i=-1):
        """從牌組中移除並回傳一張牌。
        i: 要移除的牌的索引，預設為最後一張
        """
        return self.cards.pop(i)

    def shuffle(self):
        """洗牌，打亂牌組中的牌順序。"""
        random.shuffle(self.cards)

    def move_cards(self, hand, num=1):
        """將指定數量的牌從牌組移到手牌中。
        hand: 目標手牌物件
        num: 要移動的牌數，預設為1
        """
        for i in range(num):
            hand.add_card(self.pop_card())

    def cards_size(self):
        """回傳牌組中的牌數。"""
        return len(self.cards)

class Hand(Deck):
    """代表玩家的手牌，繼承自 Deck 類別。"""
    def __init__(self, label=''):
        """初始化手牌。
        label: 手牌的標籤，預設為空字串
        """
        self.cards = []
        self.label = label

    