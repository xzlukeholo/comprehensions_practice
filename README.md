# Python Comprehensions Practice

這是一個用於練習 Python Comprehensions（推導式）的微型專案，包含了 List、Set 與 Dictionary Comprehension 的實務應用範例。

## 練習內容 (Exercises)

本練習分為四個部分，涵蓋了資料處理中常見的情境：
1. **Dictionary Comprehension**：結合 `zip` 處理雙陣列，並加入條件判斷（`if...else`）來建立商品營收等級字典。
2. **Set Comprehension**：快速過濾名單中的重複項目（訂單城市），並計算不重複的資料總數。
3. **List Comprehension**：將傳統的 `for` 迴圈與 `if` 條件式改寫為更簡潔、Pythonic 的寫法。
4. **綜合應用**：
   * 整合多個陣列（商品、營收、成本）計算毛利。
   * 使用 `enumerate` 加上起始值（`start=1`）進行格式化輸出。
   * 根據指定條件（營收 >= 80000）篩選出高營收商品陣列。