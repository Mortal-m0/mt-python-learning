# test17 - 第5课 列表、循环、input、if/in 判断、函数定义与调用
# 模拟小卖部购买流程


def open_shop():
    # 商品列表，装三件商品
    goods = ["红药水", "蓝药水", "回城卷轴"]

    # 打印商品总数，len(goods) 量列表长度
    print(f"欢迎光临！本店共有{len(goods)}件商品")

    # 遍历商品，逐个打印
    for s in goods:
        print(f"本店售卖{s}。")

    # 输入要买的商品名，input 返回字符串
    buy_item = input("老板，你想买什么？（请输入商品名）：")

    # in 判断商品名在不在列表里
    if buy_item in goods:
        print("购买成功！曹操赚到了钱！")
    else:
        print("抱歉，本店没有这个商品。")


print("---曹操的小卖部---")
open_shop()