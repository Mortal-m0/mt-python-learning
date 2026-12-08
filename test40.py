# test40 - 第6课综合实战：文件读写 + 脏数据清洗 + 字典累加 + 汇总写文件
# 数据格式：姓名,水果,数量,单价
# 脏数据：数量或单价为空，跳过

# ========== 第1段：写入原始数据 ==========
with open("data.txt", "w", encoding="utf-8") as f:
    f.write("张三,苹果,10,5.5\n")
    f.write("李四,香蕉,5,3.2\n")
    f.write("张三,苹果,2,5.5\n")
    f.write("王五,橙子,,4.0\n")   # 数量为空，脏数据
    f.write("赵六,香蕉,3,\n")     # 单价为空，脏数据
    f.write("张三,葡萄,1,12.0\n")

# ========== 第2段：读文件，清洗数据 ==========
with open("data.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

clean_data = []
for line in lines:
    line = line.strip()
    row = line.split(",")
    # 跳过脏数据：不是4列，或数量/单价为空
    if len(row) != 4 or row[2] == "" or row[3] == "":
        continue
    item_dict = {
        "name": row[0],
        "fruit": row[1],
        "qty": float(row[2]),
        "price": float(row[3])
    }
    clean_data.append(item_dict)

print("---清洗后的干净数据---")
print(clean_data)

# ========== 第3段：字典累加，算每个人总花费 ==========
total_bill = {}
for item in clean_data:
    name = item["name"]
    cost = item["qty"] * item["price"]
    if name in total_bill:
        total_bill[name] = total_bill[name] + cost
    else:
        total_bill[name] = cost

print("---每个人总共花了多少钱---")
print(total_bill)

# ========== 第4段：写入汇总文件 ==========
with open("summary.txt", "w", encoding="utf-8") as f:
    for name, money in total_bill.items():
        f.write(f"{name}:{money}元\n")

print("---写入完毕，请去左边查看 summary.txt---")