# test9 - 第4课 input + int 转换、if/elif/else、for + range、累加、f-string
# 模拟施法次数限制

print("---曹操施法模拟器---")

# 技能名
skill_name = "火球术"

# 输入施法次数，input 返回字符串
times_str = input("你想连续释放几次技能？（1-10次）：")

# int 转成整数
times = int(times_str)

# 总伤害从 0 开始累加
total_damage = 0

# 次数 <= 0：不合法
if times <= 0:
    print("次数不能小于1，你被敌人嘲笑了！")

# 次数 > 5：法力不够
elif times > 5:
    print("法力值不够支撑这么多次施法，强制退出！")

# 其余情况：正常施法
else:
    for i in range(1, times + 1):
        total_damage = total_damage + 100
        print(f"第{i}次释放{skill_name}，造成100点伤害！")
    print(f"施法结束，累计造成{total_damage}点伤害！")