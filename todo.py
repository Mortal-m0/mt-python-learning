todo_list = []

while True:
    print("\n--- 您的待办事项 ---")
    print("1. 查看待办")
    print("2. 添加待办")
    print("3. 退出")

    choice = input("请输入您的选择（1/2/3）：")

    if choice == "1":
        print("--- 当前待办 ---")
        if len(todo_list) == 0:
            print("空空如也，快去添加吧！")
        else:
            for item in todo_list:
                print(f"- {item}")

    elif choice == "2":
        new_task = input("请输入新的待办事项：")
        todo_list.append(new_task)
        print(f"✅ 已添加：{new_task}")

    elif choice == "3":
        print("退出系统，拜拜！")
        break
    else:
        print("输入错误，请重新输入！")