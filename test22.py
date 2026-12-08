# test22 - 第6课 文件读写：写、读、追加、再读

# 1. 覆盖写模式 "w"：清空原内容，写入三行
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("曹操\n")
    f.write("周瑜\n")
    f.write("改变世界\n")

# 2. 只读模式 "r"：一次读出全部内容并打印
with open("notes.txt", "r", encoding="utf-8") as f:
    print(f.read())

# 3. 追加模式 "a"：在文件末尾接着写，不清空
with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("第6课文件读写\n")

# 4. 只读模式 "r"：再次读出全部内容并打印
with open("notes.txt", "r", encoding="utf-8") as f:
    print(f.read())