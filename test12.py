# test12 - 第4课 条件判断：if / elif / else、and / or、for + range、input + float/int 转换
# 模拟精力状态评估


def evaluate_energy():
    # 输入睡眠时长，float 转成小数
    sleep_hours = float(input("请输入你昨晚睡了几个小时："))

    # 输入精力值，int 转成整数
    energy = int(input("请输入你现在的精力值（1-10）："))

    # 睡眠 >= 7 且 精力 >= 8：满血
    if sleep_hours >= 7 and energy >= 8:
        print("---状态：满血复活！---")
        # range(1, 4) 生成 1、2、3，不含 4
        for i in range(1, 4):
            print(f"第{i}次提醒：今天必须干翻大项目！")

    # 睡眠 < 7 或 精力 < 5：疲惫
    elif sleep_hours < 7 or energy < 5:
        print("---状态：极度疲惫---")
        print("今天别卷了，早点休息！")

    # 其余情况：勉强能战
    else:
        state = "勉强能战"
        print(f"---状态：{state}。建议泡杯咖啡！---")


evaluate_energy()