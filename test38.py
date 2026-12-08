# test38 - 第8课 函数进阶：*args 可变位置参数（variable positional arguments）
# 验证调用时传几个参数都行，全部装进 args 元组


# *args：可变位置参数（variable positional arguments）
# 意思是：调用时传几个参数都行，全部装进 args 这个元组
def add_all(*args):
    print("args 里装的是：", args)
    total = 0
    for n in args:
        total = total + n
    return total


# 传 3 个
print("3个数相加：", add_all(1, 2, 3))

# 传 5 个
print("5个数相加：", add_all(10, 20, 30, 40, 50))

# 一个都不传
print("0个数相加：", add_all())