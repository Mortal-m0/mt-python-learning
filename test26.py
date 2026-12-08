# test26 - 第6课 文件读写：写、追加、读、逐行打印、统计行数

# 1. 覆盖写模式 "w"：清空原内容，写入两行
with open("log.txt", "w", encoding="utf-8") as f:
    f.write("曹操\n")
    f.write("周瑜\n")

# 2. 追加模式 "a"：在文件末尾接着写，不清空
with open("log.txt", "a", encoding="utf-8") as f:
    f.write("改变世界\n")

# 3. 只读模式 "r"：读出所有行，返回列表
with open("log.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

# 4. 逐行打印，strip() 去掉每行末尾的换行符
for line in lines:
    print(line.strip())

# 5. 打印总行数，f-string 把 len(lines) 塞进字符串
print(f"总行数 {len(lines)}")