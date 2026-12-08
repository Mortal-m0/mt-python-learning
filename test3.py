# test3 - 第2课 input + float/int 转换、if/elif/else、and 逻辑运算、f-string
# 模拟睡眠和精力状态判断

print("---曹操，我来了！---")

# 输入睡眠时长，input 返回字符串
sleep_hours = input("请输入你昨晚睡了几个小时：")

# float 转成小数
sleep = float(sleep_hours)

# 输入精力值
energy_level = input("请输入你现在的精力值（1-10分）：")

# int 转成整数
energy = int(energy_level)

# 四种情况，四个分支
if sleep >= 7 and energy >= 8:
    print("满血复活！今晚必须干翻大项目！")
elif sleep >= 7 and energy < 8:
    print("睡得不错，但可能需要泡杯咖啡提提神。")
elif sleep < 7 and energy >= 8:
    print("虽然没睡够，但精神状态极佳，冲！")
else:
    print("极度疲惫，建议今晚只做轻量复习，早点休息。")