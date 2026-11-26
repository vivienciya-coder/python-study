def analyze_orders(orders: list[dict], min_amount: float = 100.0) -> tuple[list[str], set[str], float]:
    # 1. 列表推导式：过滤出已支付且达标的订单，并格式化成字符串列表
    valid_logs = [
        f"订单[{item['id']}] - 客户:{item.get('user', '匿名')} - 金额:¥{item['amount']:.2f}"
        for item in orders
        if item.get("status") == "paid" and item.get("amount", 0) >= min_amount
    ]

    # 2. 集合推导式：提取达标客户名单，利用 set 自动去重
    vip_users = {
        item.get("user", "匿名")
        for item in orders
        if item.get("status") == "paid" and item.get("amount", 0) >= min_amount
    }

    # 3. 标准循环与累加：计算所有达标订单的总金额
    total_revenue = 0.0
    for item in orders:
        if item.get("status") == "paid" and item.get("amount", 0) >= min_amount:
            total_revenue += item["amount"]
        elif item.get("status") == "pending":
            pass  # 占位符：表示什么都不做，跳过待支付订单

    # 4. 多值返回（自动打包成元组 tuple）
    return valid_logs, vip_users, total_revenue


# 原始数据：列表(list) 嵌套 字典(dict)
raw_orders = [
    {"id": "A01", "user": "张三", "amount": 250.5, "status": "paid"},
    {"id": "A02", "user": "李四", "amount": 80.0, "status": "paid"},
    {"id": "A03", "user": "张三", "amount": 500.0, "status": "paid"},
    {"id": "A04", "amount": 300.0, "status": "pending"},  # 缺少 user 字段
]

# 5. 元组解包与函数关键字传参
logs, vips, total = analyze_orders(raw_orders, min_amount=100.0)

# 6. 带索引遍历输出
for idx, text in enumerate(logs, start=1):
    print(f"{idx}. {text}")

print(f"去重VIP客户: {vips} | 总营收: ¥{total:.2f}")
