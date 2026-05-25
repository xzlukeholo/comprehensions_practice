# 題目一:
# 建立一個「商品：營收等級」的字典：
# >50000 高營收
# 預期輸出:
# {'耳機': '高營收', '鍵盤': '高營收', '滑鼠': '低營收'}

products = ["耳機", "鍵盤", "滑鼠"]
revenues = [50000, 80000, 30000]

revenue_level = {product: "高營收" if revenue >
                 50000 else "低營收" for product, revenue in zip(products, revenues)}

print(revenue_level)
# 題目二:
# 假設有訂單來源城市：orders = ["高雄", "台北", "高雄", "台中", "台北", "台南"]
# 想知道總共有幾個不同城市：
# 請列出所有不同城市+不同城市的數量


orders = ["高雄", "台北", "高雄", "台中", "台北", "台南"]


unique_orders = {unique_order for unique_order in orders}

print(f"{', '.join(unique_orders)}| 總數:{len(unique_orders)}")

# 題目三:
# 改寫的更Pythonic:
'''
numbers= [18, 27, 38, 4, 5, 6, 7, 8, 9, 10, 11]
result = []

for number in numbers:
    if number > 10:
        result.append(number * 2)
'''
numbers = [18, 27, 38, 4, 5, 6, 7, 8, 9, 10, 11]
result = []

result = [number * 2 for number in numbers if number > 10]

print(result)

# 題目四:
# 假設有商品資料：
products = ["耳機", "鍵盤", "滑鼠", "螢幕"]
revenues = [50000, 120000, 30000, 90000]
costs = [30000, 70000, 25000, 60000]
# 1.請利用Comprehension計算算每個商品毛利後,印出並附上序號。 2.找出並高營收(high_revenue_products)(>= 80000)商品:
# 3.建立商品毛利字典,請輸出:{'耳機': 20000, '鍵盤': 50000, '滑鼠': 5000, '螢幕': 30000}
profits = [revenue - cost for revenue, cost in zip(revenues, costs)]
for number, (product, profit) in enumerate(zip(products, profits), start=1):
    print(f"{number}.{product} 毛利:{profit}")

high_revenue_products = [product for product, revenue in zip(
    products, revenues) if revenue >= 80000]
print(f"高營收商品:{', '.join(high_revenue_products)}")

product_profits = {product: revenue - cost for product,
                   revenue, cost in zip(products, revenues, costs)}

print(product_profits)
