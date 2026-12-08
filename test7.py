# test7 - 第3课 for + range 倒序、while 循环、f-string
# 模拟游戏倒计时和战斗

print("---游戏倒计时开始---")

# range(3, 0, -1)：从 3 开始，到 0 之前停，每次减 1，生成 3、2、1
for i in range(3, 0, -1):
    print(f"第{i}遍")

print("---开始闯关---")

# hp 从 3 开始，while 条件 hp > 0 成立就循环
hp = 3
while hp > 0:
    print(f"我还活着，继续战斗！{hp}")
    # 每次循环 hp 减 1，减到 0 时条件不成立，退出循环
    hp = hp - 1

print("---Game Over。---")