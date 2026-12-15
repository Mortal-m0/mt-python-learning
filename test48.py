# test48 - 第12课 模块导入：import 与 random 随机模块
# 用现成工具箱做随机抽签和随机数

# 导入 random 工具箱（import module）
# 不写这行，下面没法用 random
import random

# 1. 随机生成 1 到 10 之间的整数（包含 1 和 10）
# random.randint(起点, 终点)：随机整数（random integer）
lucky_num = random.randint(1, 10)
print("随机幸运数字（lucky number）：", lucky_num)

# 2. 从列表里随机抽一个元素
# random.choice(列表)：随机选一个（random choice）
heroes = ["曹操", "周瑜", "诸葛亮"]
lucky_hero = random.choice(heroes)
print("随机抽中的英雄（lucky hero）：", lucky_hero)

# 3. 随机打乱列表顺序
# random.shuffle(列表)：原地洗牌（shuffle in place），直接改原列表，没有返回值
random.shuffle(heroes)
print("打乱后的英雄顺序：", heroes)