# test13 - 第5课 列表：创建、索引、append、len、循环、f-string
# 模拟技能列表管理

# 技能列表，装三个技能
skills = ["火球术", "雷电术", "冰冻术"]

# 打印整个列表
print(skills)

# 索引 0：第一个技能
print(skills[0])

# 索引 1：第二个技能
print(skills[1])

# 索引 -1：最后一个技能（负索引从末尾数）
print(skills[-1])

# 往列表末尾追加一个技能
skills.append("陨石术")

# 打印当前技能总数，len(skills) 量列表长度
print(f"学会了新技能！当前技能总数：{len(skills)}个")

print("---开始清点技能---")

# 遍历技能列表，逐个打印
for s in skills:
    print(f"技能：{s}")