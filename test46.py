# test46 - 第10课 集合进阶：交集、并集、差集

# 两个技能池
skill_A = {"火球术", "雷电术", "冰冻术"}
skill_B = {"雷电术", "陨石术", "冰冻术"}

print("技能A：", skill_A)
print("技能B：", skill_B)

# 1. 交集（Intersection）：两个人都会的技能（用 & 符号）
# 意思是：既在 A 里，又在 B 里
common_skills = skill_A & skill_B
print("两人都会的交集技能：", common_skills)

# 2. 并集（Union）：两个人加起来的所有技能（用 | 符号，竖线）
# 意思是：把 A 和 B 合并，重复的自动去掉
all_skills = skill_A | skill_B
print("合并后的并集技能：", all_skills)

# 3. 差集（Difference）：A 会但 B 不会的技能（用 - 符号）
# 意思是：从 A 里面，把 B 也有的挖掉
only_A_skills = skill_A - skill_B
print("A 独有但 B 没有的差集技能：", only_A_skills)