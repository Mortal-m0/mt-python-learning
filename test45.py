# test45 - 第10课 集合（Set）：自动去重

# 1. 创建一个包含重复元素的列表
fruits_list = ["苹果", "香蕉", "苹果", "橙子", "香蕉", "西瓜"]
print("原始列表（有重复）：", fruits_list)

# 2. 将列表转换成集合
# 用 set() 函数把列表转过去，重复的会自动消失
fruits_set = set(fruits_list)
print("转换成的集合（自动去重）：", fruits_set)

# 3. 集合没有索引，下面这行如果运行会报错，你可以自己试一下
# print(fruits_set[0])

# 4. 如果你想变回列表（且保留去重后的结果），再转回来
new_list = list(fruits_set)
print("变回列表（无重复，但顺序变了：）", new_list)