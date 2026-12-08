# test10 - 第4课 函数定义与调用、for + range、累加、f-string
# 模拟火球术施法伤害统计


def cast_spell(times):
    # 总伤害从 0 开始累加
    total_damage = 0

    # range(1, times + 1) 生成 1 到 times，含 times
    for i in range(1, times + 1):
        # 每次释放加 100 点伤害
        total_damage = total_damage + 100
        print(f"第{i}次释放火球，造成100点伤害！")

    # 循环结束，打印累计伤害
    print(f"施法结束，累计造成{total_damage}点伤害！")


print("---改造你的“火球术模拟器”---")
cast_spell(3)