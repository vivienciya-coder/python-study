#业务场景：运营部导出了今天网站访问的原始日志，
# 每条记录是 (用户IP, 访问页面)。由于前端埋点抖动，产生了大量完全重复的上报记录。
# [] 列表 有序可增删改 
# 剔除重复日志后，
# 按顺序打印出每一条有效访问记录，格式为：IP: 192.168.1.1 访问了 /home（注意保持每条记录的字段顺序绝对不能乱）。
from pprint import pprint
logs = [
    ("192.168.1.1", "/home"),
    ("192.168.1.2", "/pricing"),
    ("192.168.1.1", "/home"),
    ("192.168.1.3", "/about"),
]
# 去重 set去重后 顺序可能打乱
filter_logs = set(logs)
filter_logs1 = list(dict.fromkeys(logs))
# 去重复后 保持顺序 formkeys（）
# pprint(filter_logs1)
for ipId,pathName in filter_logs:
    print(f"IP: {ipId} 访问了 {pathName}")
# 仓库系统传回一批商品的实时库存数字（负数代表系统同步异常的脏数据）。
#写一个函数，过滤掉负数脏数据后，
# 找出所有**库存紧张（小于 10 件，含 0 件）**的商品库存数字，把它们收进一个新列表里返回并打印出来（期望结果：`[8, 0, 4]`）。
stocks = [15, -3, 8, 0, 22, -1, 4]
def findVaildNum(orderList:list)->list[int]:
    newList = [] 
    for item in orderList:
        print(item)
        if 0<=item<10:
            newList.append(item)
    return newList
                
# print(f"{findVaildNum(stocks)}")

#业务场景：客服系统拉出了一批今日工单的状态流水，需要统计每种状态的工单各有多少个。
tickets = ["open", "closed", "open", "pending", "closed", "open"]
titcketsType = {}
for status in tickets:
    if status in titcketsType:
        titcketsType[status]+=1
    else:
        titcketsType[status]=1
print(titcketsType)

for status_text,status_count in titcketsType.items():
    print(f"状态{status_text}共{status_count}单")

#找出数据 <=25的候选人
candidates = {"张三": 22, "李四": 30, "王五": 25, "赵六": 18}
finalal_data = {name:fund for name,fund in candidates.items() if fund>=25 }
print(finalal_data)