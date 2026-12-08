# test19 - 第5课 列表、字典、循环、f-string
# 遍历玩家列表，打印名字和血量

players = [
    {"name": "曹操", "hp": 100},
    {"name": "周瑜", "hp": 999}
]

for p in players:
    print(f"玩家：{p['name']}，血量：{p['hp']}")