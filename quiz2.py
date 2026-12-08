# quiz2 - 第7课小测：循环 + 列表（考 for / range / len / append）
# 1. 创建列表 fruits = ["苹果", "香蕉", "橙子"]；
# 2. 用 for 循环打印每个水果；
# 3. 用 len() 打印列表长度；
# 4. 用 append() 往列表加“西瓜”；
# 5. 再打印整个列表。

fruits = ["苹果", "香蕉", "橙子"]

# 循环打印每个水果
for fruit in fruits:
    print(fruit)

# 打印列表长度
print(len(fruits))

# 往列表末尾加西瓜
fruits.append("西瓜")

# 打印整个列表
print(fruits)