# test36 - 第7课 函数基础：提前返回 early return、卫语句 guard clause
# 验证 return 一执行，函数当场结束


# 定义函数：检查分数是否及格
def check_score(score):
    # 如果分数小于 60，直接 return 返回“不及格”，函数到此结束
    if score < 60:
        return "不及格"
    # 能走到这一行，说明上面没 return，分数 >= 60
    return "及格"


# 调用：传 50
print(check_score(50))

# 调用：传 80
print(check_score(80))