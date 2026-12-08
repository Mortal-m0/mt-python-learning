# test27 - 第6课C 异常处理（文件不存在 FileNotFoundError / 无权限 PermissionError / 编码错误 UnicodeDecodeError）

# 第1段：打开不存在的文件，抓 FileNotFoundError
try:
    with open("test.txt", "r", encoding="utf-8") as f:
        content = f.read()
        print(content)
except FileNotFoundError:
    print("文件不存在，检查路径")
except PermissionError:
    print("没有权限打开这个文件")
except UnicodeDecodeError:
    print("编码不对，试试别的 encoding")
finally:
    print("不管成不成，这句都会执行")

# 第2段：用 utf-8 写、ascii 读，故意制造编码错误 UnicodeDecodeError
try:
    with open("chinese.txt", "w", encoding="utf-8") as f:
        f.write("你好，曹操")
    with open("chinese.txt", "r", encoding="ascii") as f:
        content = f.read()
        print(content)
except FileNotFoundError:
    print("文件不存在，检查路径")
except PermissionError:
    print("没有权限打开这个文件")
except UnicodeDecodeError:
    print("编码不对，试试别的 encoding")
finally:
    print("不管成不成，这句都会执行")

# 第3段：utf-8 写、utf-8 读，正常读取
try:
    with open("chinese.txt", "w", encoding="utf-8") as f:
        f.write("你好，曹操")
    with open("chinese.txt", "r", encoding="utf-8") as f:
        content = f.read()
        print(content)
except FileNotFoundError:
    print("文件不存在，检查路径")
except PermissionError:
    print("没有权限打开这个文件")
except UnicodeDecodeError:
    print("编码不对，试试别的 encoding")
finally:
    print("不管成不成，这句都会执行")   