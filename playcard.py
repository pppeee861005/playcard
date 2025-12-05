



# 匯入必要的模組
import random
import time
from card import Deck, Hand

# 定義一個函數來模擬遊戲
def simulate_game():
    # 創建一個新的牌組並洗牌
    deck = Deck()
    deck.shuffle()

    # 詢問玩家名字
    player1_name = input("1 號玩家，請輸入你的名字：")
    player2_name = input("2 號玩家，請輸入你的名字：")

    # 創建玩家的手牌
    player1_hand = Hand(player1_name)
    player2_hand = Hand(player2_name)

    # 模擬回合
    round_num = 1
    while deck.cards_size() > 0:
        print(f"回合： {round_num} ---")

        # 發牌給玩家
        player1_card = deck.pop_card()
        player2_card = deck.pop_card()

        # 印出玩家手中的牌
        print(f"{player1_name}： {player1_card}")
        print(f"{player2_name}： {player2_card}")

        # 比較牌的大小
        if player1_card > player2_card:
            # player1 的牌大，將自己的牌給 player2
            print(f"{player1_name} 贏得此回合！將 {player1_card} 給 {player2_name}")
            player2_hand.add_card(player1_card)  # 贏家給牌給輸家
            player2_hand.add_card(player2_card)  # 輸家保留自己的牌
        elif player2_card > player1_card:
            # player2 的牌大，將自己的牌給 player1
            print(f"{player2_name} 贏得此回合！將 {player2_card} 給 {player1_name}")
            player1_hand.add_card(player2_card)  # 贏家給牌給輸家
            player1_hand.add_card(player1_card)  # 輸家保留自己的牌
        else:
            # 牌一樣大，各拿各的
            print("此回合平手！")
            player1_hand.add_card(player1_card)
            player2_hand.add_card(player2_card)

        # 每回合停頓1秒
        time.sleep(1)

        # 增加回合數
        round_num += 1

    # 印出遊戲結束訊息
    print("Game Over..整副牌已經發完")

    # 印出玩家手牌數量
    print(f"{player1_name} 有 {player1_hand.cards_size()} 張牌")
    print(f"{player2_name} 有 {player2_hand.cards_size()} 張牌")

    # 決定勝負 - 牌數較少者獲勝
    if player1_hand.cards_size() < player2_hand.cards_size():
        print(f"{player1_name} 贏！")
    elif player2_hand.cards_size() < player1_hand.cards_size():
        print(f"{player2_name} 贏！")
    else:
        print("平手！")

# 執行模擬
simulate_game()
