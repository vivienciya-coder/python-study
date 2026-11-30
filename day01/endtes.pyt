from pprint import pprint
# 1. 合法部门与月度预算上限（单位：元）
dept_budgets = {
    "AI研发部": 5000.0,
    "市场运营部": 2000.0,
    "智能农机部": 3500.0,
}

# 2. 内部人员花名册：(工号, 姓名, 所属部门)
employees = [
    ("E001", "张伟", "AI研发部"),
    ("E002", "李娜", "市场运营部"),
    ("E003", "王强", "智能农机部"),
    ("E004", "赵敏", "AI研发部"),
    ("E005", "孙悟空", "花果山外包部"),  # 非法/未登记部门人员
]

# 3. 网关原始调用流水：(请求ID, 工号, 消耗Token数, 单价_元每千Token, 调用状态)
raw_api_logs = [
    ("REQ_101", "E001", 150000, 10.0, "success"),
    ("REQ_102", "E002", 80000, 15.0, "success"),
    ("REQ_101", "E001", 150000, 10.0, "success"),  # 脏数据：网关重试导致的完全重复日志
    ("REQ_103", "E003", -5000, 10.0, "success"),  # 脏数据：负数Token异常
    ("REQ_104", "E004", 400000, 10.0, "success"),
    ("REQ_105", "E002", 100000, 15.0, "failed"),  # 失败请求：不计费
    ("REQ_106", "E005", 200000, 10.0, "success"),  # 越权调用：所属部门不在预算名单内
    ("REQ_107", "E999", 50000, 10.0, "success"),  # 幽灵账号：工号不在花名册内
    ("REQ_108", "E003", 250000, 12.0, "success"),
    ("REQ_109", "E002", 60000, 15.0, "success"),
]

# 1. 去重 + 基础清洗
clear_logs = list(dict.fromkeys(raw_api_logs))
pass_logs = [
    log
    for log in clear_logs
    if log[4] == "success" and log[2] > 0 and log[3] > 0
]

# 2. 构建合规员工维表：{工号: (姓名, 部门)}
valid_emp = {
    eid: (name, dept) for eid, name, dept in employees if dept in dept_budgets
}

# 3. 准备最终要用的结果容器（零中间冗余变量）
valid_count = 0
illegal_logs = []
dept_spending = {dept: 0.0 for dept in dept_budgets}
user_spending = {}

# 4. 一轮遍历，所有指标一步到位！
for req_id, emp_id, token, price, _ in pass_logs:
    if emp_id not in valid_emp:
        illegal_logs.append(req_id)
        continue  # 违规单直接跳过，进入下一条

    # 合规单：直接拆出姓名和部门，同步累加两张账单
    valid_count += 1
    cost = (token / 1000) * price
    name, dept = valid_emp[emp_id]

    dept_spending[dept] += cost
    user_spending[name] = user_spending.get(name, 0.0) + cost

# 5. 两个推导式直接出榜单
over_budget = [
    dept for dept, cost in dept_spending.items() if cost > dept_budgets[dept]
]
vip_users = [name for name, cost in user_spending.items() if cost >= 2000]

# 6. 打印最终简报
print("=== 月度 AI 算力账单审计简报 ===")
print(f"有效合规调用: {valid_count} 笔 | 合法总营收: {sum(dept_spending.values()):.2f} 元")
print(f"违规/异常拦截单号: {illegal_logs}")
print(f"各部门算力消费明细: {dept_spending}")
print(f"预算超支预警部门: {over_budget}")
print(f"算力消耗大户(>=2000元): {vip_users}")


