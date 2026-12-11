# test43 - 第9课 列表推导式（List Comprehension）
# 对比传统循环和列表推导式

# 原始列表
numbers = [1, 2, 3, 4, 5]

# ========== 传统写法 ==========
# 先建一个空盒子
squared_old = []

# 循环遍历，算平方，塞进盒子
for n in numbers:
    squared_old.append(n * n)

print("传统写法的结果：", squared_old)


# ========== 列表推导式写法 ==========
# 语法：[对变量的操作 for 变量 in 原列表]
# 下面这行，等于上面整个 for 循环和 append
squared_new = [n * n for n in numbers]

print("列表推导式的结果：", squared_new)