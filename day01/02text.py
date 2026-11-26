# 列表与列表推导式
# 基本定义：list使用[]来定义有序可变列表 列表推导式：使用表达式生成新列表的简写
# 什么时候需要：需要对列表数据进行遍历 + 过滤（进行一些处理）+数据转换 +生成新列表的时候用
# demo 需求 筛选大于100的价格并打9折 
# 分析逻辑 定义价格列表 遍历 每一个数据*对应的折扣 折扣默认为九折
prices = [10,200,300,20,500]
discounted = [p*0.9 for p in prices if p>100]
print(discounted)

# 等价表达
discountLoop = []
for n in prices:
    if n>100:
        discountLoop.append(n*0.9)
print(discountLoop)
