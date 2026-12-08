# test32 - 第7课 函数基础：默认参数 default parameter
# 验证不传 c 用默认值，传了 c 覆盖默认值


# 定义函数，c 有默认值 10（default value）
def add_three(a, b, c=10):
    return a + b + c


# 只传两个参数，c 用默认值 10
print(add_three(1, 2))

# 传三个参数，c 用传进去的 100
print(add_three(1, 2, 100))