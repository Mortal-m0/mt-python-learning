# test39 - 第8课 函数进阶：**kwargs 可变关键字参数（variable keyword arguments）
# 验证调用时传 键=值 形式的参数，全部装进 kwargs 字典


# **kwargs：可变关键字参数（variable keyword arguments）
# 调用时传 键=值 形式的参数，全部装进 kwargs 这个字典
def show_info(**kwargs):
    print("kwargs 里面装的是：", kwargs)
    for key, value in kwargs.items():
        print(key, "=", value)


# 传两个关键字参数
show_info(name="曹操", age=45)

# 传三个
show_info(city="洛阳", job="务农", level="小白")

# 一个都不传
show_info()