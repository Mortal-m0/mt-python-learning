# test21 - 第5课 列表、字典、循环、f-string、input、float、if/else
# 模拟超市收银系统

print("---曹操超市收银系统---")

# 购物车：列表里装字典，每个字典是一个商品
cart = [
    {"name": "苹果", "price": 5, "qty": 2},
    {"name": "牛奶", "price": 15, "qty": 1},
    {"name": "面包", "price": 8, "qty": 3}
]

# 总价从 0 开始累加
total_price = 0

# 遍历购物车，每个 p 是一个字典
for p in cart:
    # 小计 = 单价 × 数量
    item_total = p['price'] * p['qty']
    print(f"商品：{p['name']}，小计：{item_total}元。")
    # 累加到总价
    total_price = total_price + item_total

print(f"购物车总价：{total_price}元。")

# 输入预算，input 返回字符串，float 转成小数
budget = input("请输入你口袋里的预算：")
budget = float(budget)

# 判断预算够不够
if budget > total_price:
    print(f"支付成功！找零{budget - total_price}元。")
else:
    print(f"余额不足！还差：{total_price - budget}元。")