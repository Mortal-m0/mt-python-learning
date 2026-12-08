# test8 - 第4课 input + float 转换、for + range、累减、if/else
# 模拟三回合战斗

print("---曹操初战大魔王---")

# 玩家血量 100，Boss 血量 150
player_hp = 100
boss_hp = 150

# 输入攻击力，input 返回字符串
attack = input("请输入你的攻击力（1-50）：")

# float 转成小数
player_attack = float(attack)

# 打三回合
for i in range(1, 4):
    # Boss 掉血
    boss_hp = boss_hp - player_attack
    print(f"第{i}回合，你砍了Boss{player_attack}滴血，Boss还剩{boss_hp}滴血！")

    # 玩家掉血
    player_hp = player_hp - 20
    print(f"Boss反击，扣你的血，你还剩{player_hp}滴血！")

# 三回合后判断 Boss 死没死
if boss_hp <= 0:
    print("太强了曹操！大魔王被你砍死了！")
else:
    print("你没能杀掉大魔王，快回家继续修炼吧！")