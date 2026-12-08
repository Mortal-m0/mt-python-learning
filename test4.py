# test4 - 第2课 input + float 转换、变量赋值、if/else、f-string
# 模拟宵夜预算判断

print("---你加班到凌晨，肚子饿了想去吃顿宵夜。---")

# 输入口袋里有多少钱，input 返回字符串
money_str = input("请输入你口袋里有多少钱：")

# float 转成小数
money = float(money_str)

# 输入宵夜花费
cost_str = input("请输入这顿宵夜要花多少钱：")

# float 转成小数
cost = float(cost_str)

# 够钱：算剩余；不够：算差额
if money >= cost:
    left_money = money - cost
    print(f"太好了！买得起，吃完还剩{left_money}块钱！")
else:
    short_money = cost - money
    print(f"钱不够啊兄弟，还差{short_money}块钱！")