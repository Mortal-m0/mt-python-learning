# test25 - 第6课 文件读写：写、读、追加、再读、逐行打印、统计行数

# 1. 覆盖写模式 "w"：清空原内容，写入三行
with open("diary.txt", "w", encoding="utf-8") as f:
    f.write("曹操\n")
    f.write("周瑜\n")
    f.write("改变世界\n")

# 2. 只读模式 "r"：一次读出全部内容并打印
with open("diary.txt", "r", encoding="utf-8") as f:
    print(f.read())

# 3. 追加模式 "a"：在文件末尾接着写，不清空
with open("diary.txt", "a", encoding="utf-8") as f:
    f.write("第6课A+B\n")

# 4. 只读模式 "r"：读出所有行，返回列表
with open("diary.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

# 5. 逐行打印，strip() 去掉每行末尾的换行符
for line in lines:
    print(line.strip())

# 6. 打印总行数，f-string 把 len(lines) 塞进字符串
print(f"总行数 {len(lines)}")