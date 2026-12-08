# test29 - 第7课 函数基础：形参 parameter、实参 argument、函数内部打印
# 验证调用时实参按位置赋给形参

# 定义函数（define a function），a 和 b 是形参（parameter），只是名字
def show(a, b):
    # 在函数内部打印 a 和 b 的值
    print("函数内部a=", a)
    print("函数内部b=", b)

# 调用函数（call the function），3 和 5 是实参（argument），真正赋值
show(3, 5)