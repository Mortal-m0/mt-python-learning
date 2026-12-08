# test24 - 第6课 文件读写：写入成员、读出所有行、逐行打印、统计行数

# 1. 覆盖写模式 "w"：清空原内容，写入三行
with open("members.txt", "w", encoding="utf-8") as f:
    f.write("曹操\n")
    f.write("周瑜\n")
    f.write("诸葛亮\n")

# 2. 只读模式 "r"：读出所有行，返回列表
with open("members.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

# 3. 逐行打印，strip() 去掉每行末尾的换行符
for line in lines:
    print(line.strip())

# 4. 打印总行数，f-string 把 len(lines) 塞进字符串
print(f"总行数 {len(lines)}")