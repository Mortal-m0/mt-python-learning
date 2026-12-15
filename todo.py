todo_list = []

try:
    with open("todo.txt", "r", encoding="utf-8") as f:
        for line in f.readlines():
            clean_line = line.strip()
            if clean_line:
                todo_list.append(clean_line)

except FileNotFoundError:
    pass

def save_todos():
    with open("todo.txt", "w", encoding="utf-8") as f:
        for item in todo_list:
            f.write(item + "\n")

while True:
    print("\n--- 您的待办事项 ---")
    print("1. 查看待办")
    print("2. 添加待办")
    print("3. 删除待办")
    print("4. 退出")

    choice = input("请输入您的选择（1/2/3/4）：")

    if choice == "1":
        print("--- 当前待办 ---")
        if len(todo_list) == 0:
            print("空空如也，快去添加吧！")
        else:
            for item in todo_list:
                print(f"- {item}")

    elif choice == "2":
        new_task = input("请输入新的待办事项：").strip()
        if not new_task:
            print("❌ 内容不能为空！")
            continue
        todo_list.append(new_task)
        save_todos()
        print(f"✅ 已添加：{new_task}")

    elif choice == "3":
        del_task = input("请输入要删除的待办事项：").strip()
        if del_task in todo_list:
            todo_list.remove(del_task)
            save_todos()
            print(f"❎ 已删除：{del_task}")
        else:
            print("抱歉，待办列表里没有这一条！")

    elif choice == "4":
        print("退出系统，拜拜！")
        break
    else:
        print("输入错误，请重新输入！")