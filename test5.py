# test5 - 第2课 变量、数据类型、f-string、input + int 转换、if/elif/else
# 模拟装备栏展示和网吧准入判定

print("---曹操的装备栏---")

# 装备名、攻击力、重量
weapon = "键盘"
attack_power = "999"
weight = "1.5"

# 打印装备信息
print(f"我的武器是{weapon}，攻击力是{attack_power}，重量是{weight}公斤。")

print("---网吧准入判定系统---")

# 输入年龄，input 返回字符串
age_str = input("请输入你的年龄：")

# int 转成整数
age = int(age_str)

# 年龄 >= 18：成年人
if age >= 18:
    print("欢迎来到改变世界网吧，请开始你的代码修行！")

# 年龄 >= 12 且 < 18：未成年
elif age >= 12 and age < 18:
    print("未成年需要家长陪同才能进入哦。")

# 其余：小朋友
else:
    print("小朋友，快回家写作业吧！")