# set()是用{}包裹的无序 元素 绝对唯一的容易 
# 需要快速去除重复的数据或者高频判断某元素是否存在时
tags_list=["python","ai","js","java","javaee","java"]
unique_tag = set(tags_list)
print(tags_list)
print(unique_tag)
# 过滤点长度小于3的数据 Python 的集合推导式（Set Comprehension）语法，它允许你直接在大括号 {} 中编写循环和条件表达式来快速生成一个新的集合。
long_tags = {n for n in tags_list if len(n)>3}
print(long_tags)