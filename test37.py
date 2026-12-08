# test37 - 第8课 函数进阶：return 返回多个值（元组 tuple 解包 unpacking）
# 定义函数，同时返回最大值和最小值


# 定义函数：同时返回最大值和最小值
def max_min(numbers):
    # max() 和 min() 是 Python 内置函数（built-in function）
    # 一次 return 两个值，用逗号隔开，实际返回一个元组（tuple）
    return max(numbers), min(numbers)


# 调用函数，用两个变量接住，按顺序解包（unpacking）
big, small = max_min([3, 1, 9, 5])

# 打印两个结果
print("最大值（max）：", big)
print("最小值（min）：", small)