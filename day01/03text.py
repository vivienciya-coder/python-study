# dict 是用{}来表示 是键值对的集合 键命必须加引号
# 具体使用场景：描述实体的多个属性 .get() 防止崩溃
user = {"name":"希子","age":30,"sexal":"femal"}
print(user["age"])
print(user["name"])
#这个hobbit没有这个属性可以防止崩溃 得到的结果就是none
print(user.get('hobbit'))
#如果需要获取这个hobbit的属性 如果没有 就返回一个默认值 跳绳 此事 user并不会新增一个hobbit的属性
print(user.get('hobbit',"跳绳"))
# 为dict 新增键值对
user['score']=100
#.items 遍历这对象并输出键值对
# f_string 格式化字符串字面量 格式化处理一些字符串 格式为 f""里面如果里面用{}可以包裹会解析成变量 不会解析成字符串 只要涉及将变量、计算结果或函数返回值拼接进字符串，100% 优先使用 f-string
for key,value in user.items():
        print(f"{key} -> {value}")