# test35 - 第7课 函数基础：变量作用域 scope，函数内部只读全局变量
# 验证函数内部没有赋值时，能读到外面的全局变量

# 全局变量（global variable）
x = 100


def read_x():
    # 函数内部只读，不赋值
    print("函数内部读到x=", x)


# 调用函数
read_x()

# 函数外部再打印
print("函数外部x=", x)