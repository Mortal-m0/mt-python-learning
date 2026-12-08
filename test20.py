# test20 - 第5课 列表、字典、循环、f-string、if 判断
# 模拟远征军属性统计

# 军队：列表里装字典，每个字典是一个英雄
army = [
    {"name": "曹操", "job": "法师", "attack": 500, "hp": 80},
    {"name": "周瑜", "job": "刺客", "attack": 800, "hp": 120},
    {"name": "诸葛亮", "job": "战士", "attack": 300, "hp": 200}
]

# 1. 遍历军队，打印每个英雄的名字和职业
for p in army:
    print(f"英雄：{p['name']}，职业：{p['job']}")

# 2. 累加总攻击力，顺便找出血牛（hp > 100）
total_attack = 0
for p in army:
    total_attack = total_attack + p['attack']
    if p['hp'] > 100:
        print(f"{p['name']}是个血牛，血量高达{p['hp']}！")

# 3. 打印总攻击力
print(f"远征军总攻击力为：{total_attack}")