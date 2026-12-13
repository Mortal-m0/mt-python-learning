# test47 - 第11课 字典进阶：get() 方法安全取值

# 一个玩家字典
player = {"name": "曹操", "hp": 100}

# 1. 传统写法：直接中括号取值（如果键不存在会报错）
print("名字是：", player["name"])

# 2. 使用 get() 取值
# get("键名", 默认值)
print("武器是：", player.get("weapon", "赤手空拳"))
# 因为字典里没有 "weapon"，所以会返回 "赤手空拳"，不会报错

# 3. 如果你不写默认值，找不到就返回 None
print("防具是：", player.get("armor"))

# 4. 如果键存在，get() 就和普通取值一样
print("血量是：", player.get("hp", 999))