# test15 - 第5课 列表、append、循环、f-string、len
# 模拟购物车清点水果

# 购物车列表，先装两样水果
shopping_car = ["苹果", "香蕉"]

# 往列表末尾追加西瓜
shopping_car.append("西瓜")

print("---开始清点水果---")

# 遍历购物车，逐个打印
for s in shopping_car:
    print(s)

print("---清点结束---")

# 打印总数，len(shopping_car) 量列表长度
print(f"购物车里总共有{len(shopping_car)}个水果")