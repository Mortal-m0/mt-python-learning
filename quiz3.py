# quiz3 - 第7课小测：文件读写 + 异常处理（考 with open / encoding / write / read / try / except / finally）
# 1. 用 with open("quiz3.txt", "w", encoding="utf-8") as f：写入两行“第一行”、“第二行”；
# 2. 用 with open("quiz3.txt", "r", encoding="utf-8") as f：读出全部内容并打印；
# 3. 用 try / except FileNotFoundError / finally 打开不存在的 "no_such_file.txt"，抓到错误打印“文件不存在”，finally 打印“检查完毕”。

# ========== 第1段：写文件（write file） ==========
# with open(...) as f：打开文件，代码块结束自动关闭（auto close）
# "quiz3.txt"：文件名（file name），没有路径就写当前文件夹
# "w"：覆盖写模式（write mode），清空原内容再写，文件不存在会新建
# encoding="utf-8"：指定编码（encoding），中文必须写，否则可能乱码
with open("quiz3.txt", "w", encoding="utf-8") as f:
    # f.write(...)：把字符串写进文件（write to file）
    # "\n"：换行符（newline），告诉文件“这里换行”
    f.write("第一行\n")
    f.write("第二行\n")
# 出了这个代码块，文件自动关闭，不需要写 f.close()

# ========== 第2段：读文件（read file） ==========
# "r"：只读模式（read mode），只读不写，文件不存在会报错
with open("quiz3.txt", "r", encoding="utf-8") as f:
    # f.read()：一次读全部内容，返回一个字符串（string）
    # lines = ...：变量赋值，把读到的内容装进盒子 lines
    lines = f.read()
    # print(lines)：把读到的内容打印出来
    # 注意：文件里有 \n，print 自己又加一个换行，所以末尾会多一个空行
    print(lines)
# 出了代码块，文件自动关闭

# ========== 第3段：异常处理（exception handling） ==========
# try：把“可能出错”的代码放里面试跑（try to run）
try:
    # 打开一个不存在的文件，open() 这一步就会抛 FileNotFoundError
    # "no_such_file.txt"：故意写一个不存在的文件名
    # as f：如果打开成功，文件对象叫 f；但这里打开就失败，f 根本没绑定
    with open("no_such_file.txt", "r", encoding="utf-8") as f:
        # pass：占位符（placeholder），表示“这里故意什么都不写”
        # 因为 with 下面必须有缩进内容，不能空着
        # 而且 open() 那步已经报错，根本走不到这里，写 pass 只是占位
        pass
# except FileNotFoundError：专门抓“文件不存在”这一类错误
# 抓到了就执行下面缩进的内容，程序不崩
except FileNotFoundError:
    # 打印提示，说明文件不存在
    print("文件不存在")
# finally：不管前面成功还是失败，最后都执行
# 常用于收尾：关连接、清临时文件、打印“检查完毕”等
finally:
    print("检查完毕")