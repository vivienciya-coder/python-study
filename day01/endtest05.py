# 表1（资料表）：商品名称 -> 所属品类
products = {
    "iPhone": "数码",
    "MacBook": "数码",
    "咖啡机": "家电",
    "吸尘器": "家电",
}

# 表2（流水表）：(商品名称, 销售金额)
sales = [
    ("iPhone", 6000),
    ("iPhone", 4000),
    ("iPhone", 2000),
    ("咖啡机", 1500),
    ("MacBook", 12000),
    ("iPhone", 6000),
]

#每一个品类的销售额 {数码：200，家电：12000}
# 根据返回结果 新增一个 字典
res_dict = {}
for name, price in sales:
    # 1. 先检查商品在不在目录表里（防脏数据报错）
    if name in products:
        # 2. 确认安全后，再查目录拿到品类
        category = products[name]
        # 3. 用 .get() 一步完成初始化与累加
        res_dict[category] = res_dict.get(category, 0) + price

print(res_dict)  # 输出: {'数码': 30000, '家电': 1500}

# 表1（维度表）：配送片区 -> 每单配送费（单位：元）
zone_rates = {
    "核心商圈": 8.5,
    "普通住宅区": 6.0,
    "偏远工业园": 12.0,
}

# 表2（事实流水）：(骑手姓名, 配送片区)
deliveries = [
    ("张三", "核心商圈"),
    ("李四", "普通住宅区"),
    ("张三", "偏远工业园"),
    ("王五", "未知测试区"),  # 脏数据：不在单价表里的无效片区，直接跳过不计费
    ("李四", "核心商圈"),
    ("张三", "核心商圈"),
]

deliver_price = { } #名字：价格

for name,part in deliveries:
    if part in zone_rates:
        key = name
        deliver_price[key] = deliver_price.get(name,0)+zone_rates[part]
print(deliver_price)