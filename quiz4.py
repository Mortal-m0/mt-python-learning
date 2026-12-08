# quiz4 - 第7课小测：函数（考 def / return / 默认参数 / 作用域）
# 1. 定义函数 grade(score, pass_line=60)，返回“及格”或“不及格”；
# 2. 调用 grade(75) 和 grade(50)，打印结果；
# 3. 调用 grade(50, 40)，打印结果，说明 pass_line 被传参覆盖了默认值；
# 4. 在函数外部定义 x = 100，函数内部只读打印 x，函数外部再打印 x，验证作用域。

# ========== 全局变量（global variable） ==========
# x = 100：在函数外面定义变量 x，叫全局变量
# 函数里面只读能读到它，但函数里赋值不会改它
x = 100


# ========== 定义函数（define a function） ==========
# def grade(...)：定义函数，函数名 grade
# score：形参（parameter），必须传
# pass_line=60：默认参数（default parameter），不传就用 60，传了盖掉 60
def grade(score, pass_line=60):
    # 函数内部只读打印外面的 x（作用域验证）
    # 函数里没有 x = ... 赋值，所以读到的是外面的全局 x = 100
    print("函数内部x=", x)

    # if score >= pass_line：比较运算符 >=，等于也算及格
    # 注意是 >= 不是 >，边界不能漏
    if score >= pass_line:
        # return "及格"：return 是关键字不是函数，不带括号
        # 执行到这里函数当场结束，返回“及格”
        return "及格"

    # 能走到这一行，说明上面 if 不成立，即 score < pass_line
    return "不及格"


# ========== 调用函数（call the function） ==========
# grade(75)：传 score=75，pass_line 没传用默认 60
# 75 >= 60，返回“及格”
# 注意：每次调用都会先执行函数里的 print("函数内部x=", x)
print(grade(75))

# grade(50)：传 score=50，pass_line 用默认 60
# 50 >= 60 不成立，返回“不及格”
print(grade(50))

# grade(50, 40)：传 score=50, pass_line=40
# pass_line 被 40 覆盖，50 >= 40 成立，返回“及格”
print(grade(50, 40))

# 函数外部再打印 x：还是 100，因为函数里没赋值改它
print("函数外部x=", x)