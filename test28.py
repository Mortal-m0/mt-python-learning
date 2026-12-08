# test28 - 第7课 函数基础：定义函数、形参、函数体、return、调用函数
# 定义一个加法函数，返回结果

# 定义函数（define a function）
def add(a, b):
    # 函数体（function body）：把 a 和 b 相加
    result = a + b
    # 返回结果（return）
    return result

# 调用函数（call the function），把 3 和 5 传进去
answer = add(3, 5)

# 打印结果（print）
print(answer)