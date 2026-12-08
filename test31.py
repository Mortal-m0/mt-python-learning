# test31 - 第7课 函数基础：没有 return 的函数，默认返回 None
# 验证 add_print 有 print 没 return，接住的是 None


# 有 print，没有 return（print, no return）
def add_print(a, b):
    print(a + b)


# 把函数返回值接给 x
x = add_print(3, 5)

# 打印 x 的值（value of x）
print("x的值（value of x）：", x)

# 打印 x 的类型（type of x）
print("x的类型（type of x）：", type(x))