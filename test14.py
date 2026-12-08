# test14 - 第5课 列表：创建、索引、append、len、循环、f-string
# 模拟背包管理

print("---曹操的背包管理系统---")

# 背包列表，装三件物品
inventory = ["木剑", "红药水", "回城卷轴"]

# 打印整个列表
print(inventory)

# 索引 0：第一个物品
print(inventory[0])

# 索引 -1：最后一个物品（负索引从末尾数）
print(inventory[-1])

# 往列表末尾追加一件
inventory.append("屠龙刀")

# 打印当前物品总数，len(inventory) 量列表长度
print(f"添加一件新物品！当前物品总数：{len(inventory)}个")

print("---开始清点物品：---")

# 遍历背包，逐个打印
for s in inventory:
    print(f"物品{s}")