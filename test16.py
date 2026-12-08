# test16 - 第5课 列表、append、循环、f-string、len
# 模拟歌单加载

print("---曹操的歌单---")

# 歌单列表，装三首歌
playlist = ["海阔天空", "红日", "光辉岁月"]

# 往列表末尾追加一首
playlist.append("不再犹豫")

print("---开始加载歌单：---")

# 遍历歌单，逐首打印
for s in playlist:
    print(f"{s}")

# 打印总数，len(playlist) 量列表长度
print(f"歌单加载完毕，总共有{len(playlist)}首歌！")