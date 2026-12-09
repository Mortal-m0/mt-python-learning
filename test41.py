# test41 - 第8课 函数进阶：lambda 匿名函数
# 对比普通函数和 lambda 匿名函数

# 方法1：用 def 定义一个有名字的函数
def square_def(x):
    return x * x

print("def 函数的结果：", square_def(5))

# 方法2：用 lambda 定义匿名函数，并赋给变量 square_lambda
# 语法：lambda 参数: 表达式（不用写 return，表达式的结果直接返回）
square_lambda = lambda x: x * x

print("lambda 函数的结果：", square_lambda(5))

# 方法3：直接放在括号里调用（最纯粹的匿名，连变量名都不给）
print("直接调用 lambda 的结果：", (lambda x: x * x)(5))