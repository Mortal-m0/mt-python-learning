# test2 - 第1课 变量赋值、数据类型、变量重新赋值、f-string 格式化输出
# 覆盖 class1 的知识点：int、float、str 变量，重新赋值，f-string 打印

# ========== 第1段：四种基本类型变量 ==========
# 整数 int、浮点数 float、整数 int、字符串 str
overtime = 3
family_time = 4.5
delivery = 2
device = "HDMI转换器"

# f-string 把四个变量塞进一句话打印
print(f"今天早上加班{overtime}小时，下午陪家人{family_time}小时，晚上拿了{delivery}个快递，里面有一个{device}。")


# ========== 第2段：变量重新赋值 ==========
# 同一个盒子，后赋的值盖掉前面的值
name = "曹操"
print(name)

name = "周瑜"
print(name)


# ========== 第3段：多个变量组合打印 ==========
my_name = "曹操"
goal = "改变世界"
level = 1

print(f"我是{my_name}，我要{goal}，我的等级是{level}")


# ========== 第4段：收入、时间、搭档 ==========
# income 先赋 300，再赋 500，后值盖前值
income = 300
income = 500
time_cost = 1.5
partner = "周瑜"

print(f"今天收入是{income}，花了{time_cost}小时，搭档是{partner}")