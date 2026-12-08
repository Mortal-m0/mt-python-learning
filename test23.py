# test23 - 第6课 文件读写：写、读、追加、再读、打印分隔线

# 1. 覆盖写模式 "w"：清空原内容，写入三行
with open("study_log.txt", "w", encoding="utf-8") as f:
    f.write("第6课文件读写\n")
    f.write("曹操\n")
    f.write("周瑜\n")

# 2. 只读模式 "r"：一次读出全部内容并打印
with open("study_log.txt", "r", encoding="utf-8") as f:
    print(f.read())

# 3. 追加模式 "a"：在文件末尾接着写，不清空
with open("study_log.txt", "a", encoding="utf-8") as f:
    f.write("今天开始改变世界\n")

# 4. 只读模式 "r"：再次读出全部内容并打印
with open("study_log.txt", "r", encoding="utf-8") as f:
    print(f.read())

# 5. 打印分隔线，表示测试完成
print("---文件读写测试完成---")