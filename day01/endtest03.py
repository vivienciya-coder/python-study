prices = [100, 250, 80, 320]
# ：用一行列表推导式，挑出大于 100 的价格，并全部打 8 折（乘以 0.8），存入新列表 sale_prices 中。
sale_prices = [price*0.8 for price in prices if price>100]
print(sale_prices)

scores = {"Tom": 85, "Jerry": 58, "Spike": 92}
#只筛选出及格（>= 60）的学生和分数，存入 passed 中
passed = {name:score for name,score in scores.items() if score>=60}
print(passed)

fruits = {"苹果": 5, "香蕉": 3, "橙子": 8} 
#格式打印出每样水果的库存：水果: 苹果 -> 剩余 5 个
for fruit_name,count in  fruits.items():
    print(f"水果: {fruit_name} -> 剩余 {count} 个")

users = [("u1", "active"), ("u2", "banned"), ("u3", "active")]
# 态为 "active" 的记录原封不动以元组形式追加进
new_active = [(text,status)  for text,status in users if status=="active"]
print(new_active)

nums = [3, -1, 7, -5, 10]
# 定义一个带完整类型注解的函数 get_positive(data: list[int]) -> list[int]:，过滤出所有大于 0 的数字放进新列表并返回
def get_positive(data:list[int])->list[int]:
    restList = []
    for del_num in data:
        if del_num>0:
            restList.append(del_num)
    return restList
print(get_positive(nums))