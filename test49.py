# test49 - 第12课 模块进阶：from ... import ... 与 import ... as ...

# 写法1：从 random 模块里只拿出 randint 和 choice
from random import randint, choice

# 直接用函数名，不用加 random. 前缀
print("直接调用 randint：", randint(1, 10))

heroes = ["曹操", "周瑜", "诸葛亮"]
print("直接调用 choice：", choice(heroes))


# 写法2：给模块起别名（import ... as ...）
# 以后写 rd 就等于写 random
import random as rd

print("用别名调用 randint：", rd.randint(1, 10))


# 写法3：导入工具并起别名
from random import shuffle as wash

rd_list = ["曹操", "周瑜", "诸葛亮"]
wash(rd_list)   # shuffle 原地洗牌，没有返回值
print("用别名洗牌：", rd_list)