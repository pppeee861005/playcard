# 撲克牌遊戲 - 物件導向程式設計學習專案

## 📚 專案簡介

這是一個以物件導向程式設計（OOP）為核心的撲克牌遊戲專案，透過實作撲克牌遊戲來學習 Python 的類別（Class）、繼承（Inheritance）和物件操作等概念。

本專案適合 Python 初學者學習物件導向程式設計，透過實際遊戲開發來理解類別設計、繼承機制和特殊方法的應用。

## 🎯 學習重點

- **類別設計**：學習如何設計 `Card`、`Deck`、`Hand` 等類別
- **繼承機制**：理解 `Hand` 如何繼承 `Deck` 類別
- **特殊方法**：實作 `__str__`、`__lt__` 等特殊方法
- **物件操作**：練習建立物件、呼叫方法、管理狀態
- **模組化設計**：學習如何將類別和遊戲邏輯分離到不同檔案

## 🎮 遊戲規則

### 牌組結構
- **花色（Suits）**：4 種花色，大小順序為 **黑桃（Spades）> 紅心（Hearts）> 方塊（Diamonds）> 梅花（Clubs）**
- **數字（Ranks）**：1-13
  - 1 = Ace（A）
  - 2-10 = 數字牌
  - 11 = Jack（J）
  - 12 = Queen（Q）
  - 13 = King（K）

### 遊戲流程
1. 遊戲開始時，輸入兩位玩家的名字
2. 每一回合，隨機發一張牌給每個玩家
3. **比較規則**：
   - 先比較花色大小（黑桃 > 紅心 > 方塊 > 梅花）
   - 如果花色相同，再比較數字大小
4. **得分規則**：
   - 拿到較大牌的玩家，將此牌交給牌面較小的玩家
   - 牌面較小的玩家保留自己的牌
5. **勝利條件**：當整副牌（52張）發完後，**擁有較少牌數的玩家獲勝**

## 📁 檔案結構

```
playcard/
├── card.py                    # 卡牌類別模組（Card, Deck, Hand）
├── playcard.py                # 遊戲主程式
├── class_hand.py              # Hand 類別獨立檔案（練習用）
├── card.ipynb                 # Jupyter Notebook 版本（類別定義）
├── playcard.ipynb             # Jupyter Notebook 遊戲版本
├── pt_card.py                 # 練習用 Card 模組
├── pt_playcard.py             # 練習用遊戲主程式
├── card_game_flowchart.html   # 遊戲流程圖（視覺化）
├── README.md                  # 本檔案
│
├── 📚 學習文件
├── 學習日誌.md                 # 學習過程記錄
├── 學習日志_類與對象.md         # 類與對象學習筆記
├── 快速學習Card類.md           # Card 類快速學習指南
├── 系統分析card.md             # Card 類系統分析文檔
├── 提示詞.md                   # 開發提示詞記錄
└── card_game_flowchart.html   # 遊戲流程圖
```

### 檔案說明

- **核心檔案**：
  - `card.py`：包含 `Card`、`Deck`、`Hand` 三個核心類別
  - `playcard.py`：遊戲主程式，實現完整的遊戲流程

- **練習檔案**：
  - `pt_card.py`、`pt_playcard.py`：手打練習用的檔案
  - `class_hand.py`：Hand 類別的獨立實作

- **學習資源**：
  - `學習日誌.md`：記錄學習過程和心得
  - `快速學習Card類.md`：Card 類的詳細學習指南
  - `系統分析card.md`：Card 類的系統設計分析
  - `card_game_flowchart.html`：遊戲流程的視覺化圖表

## 🚀 執行方式

### 前置需求

- Python 3.6 或更高版本
- 標準函式庫（無需額外安裝套件）

### 方法一：使用 Python 腳本

```bash
# Windows
cd src/playcard
python playcard.py

# 或使用 py 命令
py playcard.py
```

### 方法二：使用 Jupyter Notebook

1. 開啟 `card.ipynb` 執行類別定義（先執行此檔案）
2. 開啟 `playcard.ipynb` 執行遊戲

### 方法三：作為模組匯入

```python
from card import Deck, Hand, Card
from playcard import simulate_game

# 直接執行遊戲
simulate_game()
```

## 💻 程式碼說明

### Card 類別

代表一張撲克牌，是整個系統的核心實體類別。

**屬性**：
- `suit`：花色（整數 1-4）
  - 1 = Clubs（梅花）
  - 2 = Diamonds（方塊）
  - 3 = Hearts（紅心）
  - 4 = Spades（黑桃）
- `rank`：數字（整數 1-13）
  - 1 = Ace（A）
  - 2-10 = 數字牌
  - 11 = Jack（J）
  - 12 = Queen（Q）
  - 13 = King（K）

**類屬性**：
- `suit_names`：花色名稱列表（類屬性，所有 Card 實例共享）
- `rank_names`：數字名稱列表（類屬性，所有 Card 實例共享）

**方法**：
- `__init__(suit=1, rank=2)`：初始化一張牌
- `__str__()`：回傳牌的字串表示（如 "Ace of Spades"）
- `__lt__(other)`：比較兩張牌的大小（先比花色，再比數字）

**設計特點**：
- 使用元組比較 `(suit, rank)` 實現簡潔的比較邏輯
- 類屬性共享映射表，節省記憶體

### Deck 類別

代表一副完整的撲克牌（52張），是牌的容器類別。

**屬性**：
- `cards`：Card 物件的列表

**方法**：
- `__init__()`：初始化 52 張牌（4 種花色 × 13 個數字）
- `__str__()`：回傳牌組的字串表示
- `shuffle()`：使用 `random.shuffle()` 洗牌
- `pop_card(i=-1)`：從牌組中移除並回傳一張牌（預設為最後一張）
- `add_card(card)`：將一張牌加入牌組
- `remove_card(card)`：從牌組中移除指定的牌
- `move_cards(hand, num=1)`：將指定數量的牌移到手牌中
- `cards_size()`：回傳牌組中的剩餘牌數

### Hand 類別

繼承自 `Deck` 類別，代表玩家的手牌。

**屬性**：
- `cards`：Card 物件的列表（繼承自 Deck）
- `label`：玩家名稱（字串）

**方法**：
- `__init__(label='')`：初始化手牌，設定玩家名稱
- 繼承所有 `Deck` 的方法來管理手牌

**設計特點**：
- 透過繼承重用 `Deck` 的所有功能
- 只需新增 `label` 屬性來標識玩家

## 📝 使用範例

```python
from card import Deck, Hand, Card

# 建立牌組並洗牌
deck = Deck()
deck.shuffle()

# 建立玩家
player1 = Hand("Tony")
player2 = Hand("Ana")

# 發牌
card1 = deck.pop_card()
card2 = deck.pop_card()

# 比較牌的大小
if card1 > card2:
    print(f"{card1} 大於 {card2}")
    player2.add_card(card1)
    player2.add_card(card2)
else:
    print(f"{card2} 大於 {card1}")
    player1.add_card(card1)
    player1.add_card(card2)
```

## 🎲 遊戲範例輸出

```
1 號玩家，請輸入你的名字：Tony
2 號玩家，請輸入你的名字：Ana
回合： 1 ---
Tony： 7 of Clubs
Ana： 2 of Hearts
Tony 贏得此回合！將 7 of Clubs 給 Ana
回合： 2 ---
Tony： 3 of Clubs
Ana： 2 of Clubs
Ana 贏得此回合！將 2 of Clubs 給 Tony
...
Game Over..整副牌已經發完
Tony 有 22 張牌
Ana 有 30 張牌
誰贏得比賽？
Tony 贏！
```

## 🔧 技術要點

### 物件導向概念

- **封裝（Encapsulation）**：將資料（`suit`、`rank`）和方法（`__str__`、`__lt__`）封裝在類別中
- **繼承（Inheritance）**：`Hand` 繼承 `Deck` 的所有功能，實現程式碼重用
- **多型（Polymorphism）**：透過 `__lt__` 實作比較運算，支援 `>`、`<` 等運算子

### Python 特殊方法

- `__init__()`：建構子，物件建立時自動呼叫
- `__str__()`：字串表示，`print()` 或 `str()` 時自動呼叫
- `__lt__()`：小於比較運算子，實作後 Python 會自動推導 `>` 運算

### 設計模式

- **值對象模式（Value Object）**：Card 類別代表不可變的值對象
- **查找表模式（Lookup Table）**：使用類屬性 `suit_names` 和 `rank_names` 作為映射表
- **繼承模式（Inheritance）**：Hand 繼承 Deck，實現「is-a」關係

### 核心演算法

**比較邏輯**：
```python
# Card.__lt__() 的實作
t1 = self.suit, self.rank  # 元組：(花色, 數字)
t2 = other.suit, other.rank
return t1 < t2  # Python 會先比較第一個元素，相同再比較第二個
```

**遊戲邏輯**：
- 每回合發兩張牌給兩位玩家
- 比較牌的大小（使用 `__lt__` 方法）
- 較大牌的玩家將牌給較小牌的玩家
- 較小牌的玩家保留自己的牌
- 最終牌數較少者獲勝

## 📖 延伸學習

### 進階練習

1. **擴展功能**：
   - 嘗試新增更多玩家（3人、4人遊戲）
   - 實作不同的遊戲規則（如：牌數較多者獲勝）
   - 加入統計功能（勝率、平均牌數、最大牌等）

2. **程式設計改進**：
   - 為 `Card` 類別新增 `__eq__()` 方法（相等性比較）
   - 為 `Card` 類別新增輸入驗證（確保 suit 和 rank 在有效範圍內）
   - 實作完整的比較運算子（`__gt__`、`__le__`、`__ge__`）

3. **使用者介面**：
   - 設計圖形化介面（GUI）使用 Tkinter 或 PyQt
   - 開發網頁版本（使用 Flask 或 Django）
   - 加入動畫效果和音效

4. **遊戲變體**：
   - 實作其他撲克牌遊戲（如：21點、大老二）
   - 加入 AI 玩家
   - 實作多人對戰模式

### 學習資源

- `快速學習Card類.md`：Card 類別的詳細學習指南
- `系統分析card.md`：Card 類別的系統設計分析
- `學習日誌.md`：學習過程和心得記錄
- `card_game_flowchart.html`：遊戲流程的視覺化圖表

## 🐛 常見問題

### Q: 為什麼 Hand 要繼承 Deck？
A: Hand 和 Deck 都需要管理 Card 物件的集合，透過繼承可以重用 Deck 的所有方法（如 `add_card`、`pop_card` 等），避免重複程式碼。

### Q: 為什麼使用元組比較而不是 if-else？
A: 元組比較更簡潔且效率更高。Python 會自動先比較第一個元素，相同時再比較第二個元素，完美符合「先比花色，再比數字」的需求。

### Q: 如何修改比較規則？
A: 修改 `Card.__lt__()` 方法中的比較邏輯即可。例如，如果希望先比數字再比花色，可以改為 `return (self.rank, self.suit) < (other.rank, other.suit)`。

## 📄 授權

本專案為學習用途，歡迎自由使用與修改。

## 👥 貢獻

歡迎提出問題、建議或改進方案！

---

**Happy Coding! 🎉**

