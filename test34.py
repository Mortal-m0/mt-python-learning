# test34 - 第7课 函数基础：变量作用域 scope，局部变量 local variable 不影响全局变量
# 验证函数内部赋值，只创建局部变量，不改外面的全局变量

# 全局变量（global variable），函数外面定义的
x = 100


def change():
    # 函数内部重新给 x 赋值
    x = 200
    print("函数内部x=", x)


# 调用函数
change()

# 函数外面再看 x
print("函数外部x=", x)