# test6 - 第2课 变量、数据类型、f-string、input + int 转换、if/elif/else
# 模拟游戏准入判定

# 英雄名换成三国人物，战斗力和速度保留
hero_name = "周瑜"
power_level = 99
speed = 8.5

# 打印英雄信息
print(f"我是{hero_name}，我的战斗力是{power_level}，速度是{speed}。")

print("---游戏准入判定---")

# 输入角色等级，input 返回字符串
level_str = input("请输入你的角色等级：")

# int 转成整数
level = int(level_str)

# 等级 >= 50：高级副本
if level >= 50:
    print("欢迎进入高级副本，BOSS在里面等你！")

# 等级 >= 20 且 < 50：中级区
elif level >= 20 and level < 50:
    print("你已进入中级区，请继续打怪升级。")

# 其余：新手村
else:
    print("新手村欢迎你，先去砍几只史莱姆吧。")