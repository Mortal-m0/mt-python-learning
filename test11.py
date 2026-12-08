# test11 - 第4课 函数定义与调用、input + float 转换、if/else、f-string
# 模拟任务结算系统

print("---曹操的任务结算系统---")


def settle_mission(base_money, hours):
    # 总金币 = 基础金币 + 加班小时 × 50
    total_gold = base_money + (hours * 50)

    # 打印结算结果，int() 把小数转成整数显示
    print(f"基础金币{base_money}，加班{hours}小时，总计获得{int(total_gold)}金币！")

    # 总金币 >= 500：加鸡腿；否则继续努力
    if total_gold >= 500:
        print("今晚可以加个大鸡腿了！")
    else:
        print("继续努力，离改变世界不远了！")


# 输入基础金币，float 转成小数
m = input("请输入任务基础金币：")
money = float(m)

# 输入加班小时数，float 转成小数
h = input("请输入加班小时数：")
hour = float(h)

# 调用函数
settle_mission(money, hour)