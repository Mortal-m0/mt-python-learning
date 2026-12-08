# test33 - 第7课 函数基础：位置参数 positional argument、关键字参数 keyword argument、默认参数 default parameter
# 定义函数，name、age 必须传，city 有默认值
def introduce(name, age, city="洛阳"):
    print("我叫", name, "今年", age, "岁，住在", city)

# 写法1：位置参数（positional argument），按顺序传
introduce("周瑜", 35)

# 写法2：关键字参数（keyword argument），按名字传
introduce(age=35, name="周瑜")

# 写法3：混合，位置参数在前，关键字参数在后
introduce("周瑜", city="长安", age=35)