from card import Deck


class Hand(Deck):
    """
    代表玩家的手牌，繼承自 Deck 類。
    
    屬性:
        cards: Card 物件的列表，用於儲存手牌
        label: 字符串，用於標識玩家的名字
    """

    def __init__(self, label=''):
        """
        初始化手牌。
        
        參數:
            label: 字符串，默認為空字符串，用於標識玩家的名字
        """
        self.cards = []
        self.label = label

