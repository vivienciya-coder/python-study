
# 1. 业务背景

# 财务部门从后台导出了一批原始订单流水，但因为系统故障，数据中混杂了重复提交的记录、测试产生的异常金额单据，
# 以及未实际成交的订单。需要开发一个数据处理脚本，清洗出有效数据并生成一份营收统计报表。

# 2. 原始数据源

# 每条记录依次代表：订单编号、客户姓名、实付金额、订单状态。
# 请编写一个函数 analyze_orders(orders: list[tuple[str, str, float, str]]) -> dict，完成以下任务：
# 1. 去重与过滤（用到 set、tuple 解包、if）：
# 	• 去除完全重复的订单记录。
# 	• 只保留状态为 "paid" 且金额 大于 0 的有效订单。
# 2. 数据统计与结构组装（用到 dict、list、for 循环）：
# 	• 计算所有有效订单的总营收（保留 2 位小数）。
# 	• 统计所有产生过有效消费的独立客户名单（去重并转为列表）。
# 	• 按客户维度统计每位客户的累计消费金额（存入字典，如 {"Alice": 449.5, ...}）。
# 3. 高价值客户筛选（用到 列表推导式）：
# 	• 在函数内部，用一行列表推导式筛选出累计消费 大于等于 500 元 的 VIP 客户名字列表。
from pprint import pprint
raw_orders = [
    ("ORD001", "Alice", 299.0, "paid"),
    ("ORD002", "Bob", -50.0, "paid"),  # 脏数据：金额为负数
    ("ORD003", "Alice", 150.5, "paid"),
    ("ORD001", "Alice", 299.0, "paid"),  # 脏数据：完全重复的订单
    ("ORD004", "Charlie", 89.0, "cancelled"),  # 未支付订单，不计入有效营收
    ("ORD005", "David", 520.0, "paid"),
    ("ORD006", "Bob", 0.0, "paid"),  # 脏数据：0元异常单
    ("ORD007", "Eve", 1200.0, "refunded"),  # 已退款订单，不计入有效营收
]
#逻辑整理
# 去重 把完全一样取消用set方法
new_orders = set(raw_orders)
# pprint(new_orders)
# 根据 名字以及状态累加
# 定义新数组 接受过滤后的数据
filter_order = []
for order_id,name,price,status in new_orders:
    if status=='paid' and price>0:
        filter_order.append((order_id,name,price,status))
    
    else: 
        pass
pprint(filter_order)
# 再根据这个filter_order 遍历 name 一样的 进行 price的加法
user_spending = {}
for order_id,name,price,status in filter_order:
    if name in user_spending:
        user_spending[name]+=price
    else:
        user_spending[name] = price
pprint(user_spending)
# 推导积累小类大于500元的客户
hi_user = [name for name,price in user_spending.items() if  price>=500]
pprint(hi_user)