# test42 - 第8课 函数进阶：lambda 配合 sort() 进行复杂排序

# 一个列表，里面装的是字典（英雄属性）
players = [
    {"name": "曹操", "hp": 80},
    {"name": "诸葛亮", "hp": 200},
    {"name": "周瑜", "hp": 120}
]

# 1. 默认情况：直接打印原列表
print("---原始顺序---")
for p in players:
    print(p)

# 2. 排序：按 hp 从小到大排（升序）
# key=lambda p: p["hp"] 的意思是：告诉 sort 函数，拿每个字典里的 "hp" 值作为排序依据
players.sort(key=lambda p: p["hp"])

print("\n---按血量从低到高排序后---")
for p in players:
    print(p)

# 3. 排序：按 hp 从大到小排（降序），加个 reverse=True
players.sort(key=lambda p: p["hp"], reverse=True)

print("\n---按血量从高到低排序后---")
for p in players:
    print(p)