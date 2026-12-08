# test30 - 第7课 函数基础：return 和 print 的区别
# 函数 A 有 return 没 print，函数 B 有 print 没 return


# 函数 A：有 return，没有 print（return, no print）
def add_return(a, b):
    # 把结果交还给调用者（return to caller）
    return a + b


# 函数 B：有 print，没有 return（print, no return）
def add_print(a, b):
    # 只在函数内部打印（print inside function）
    print(a + b)


# 调用 A：外面用 print 接住返回值
print("A的结果（result of A）：", add_return(3, 5))

# 调用 B：函数自己打印，外面不接
add_print(3, 5)