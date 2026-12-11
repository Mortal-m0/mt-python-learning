# test44 - 第9课 列表推导式进阶：带 if 过滤条件
# 找出列表里的偶数，并把它们平方

numbers = [1, 2, 3, 4, 5, 6]

# ========== 传统写法 ==========
even_squared_old = []
for n in numbers:
    if n % 2 == 0:           # 如果能被 2 整除（偶数）
        even_squared_old.append(n * n)

print("传统写法找偶数平方：", even_squared_old)

# ========== 列表推导式写法 ==========
# 语法：[操作 for 变量 in 原列表 if 条件]
even_squared_new = [n * n for n in numbers if n % 2 == 0]

print("推导式找偶数平方：", even_squared_new)