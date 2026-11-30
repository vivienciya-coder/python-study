# 题目需求
#编写一个函数 evaluate_scores(scores: list[int], pass_line: int = 60) -> list[str]，对一批学生的成绩进行批量过滤与等级评定：
# 1. 过滤规则：只处理有效分数（即 0 <= score <= 100），如果遇到负数或大于 100 的异常分数（脏数据），直接跳过不处理。
# 2. 等级评定规则（针对有效分数）：
# 	• 大于等于 90 分：标记为 "优秀"
# 	• 大于等于 pass_line（默认 60 分）且小于 90 分：标记为 "及格"
# 	• 小于 pass_line：标记为 "不及格"
# 3. 格式化输出：将每条有效成绩拼接成 "成绩: 95分 -> 等级: 优秀" 的字符串，放入结果列表中返回。
# 4. 附加挑战：在函数内部或外部，额外用一行列表推导式筛选出所有及格（>= pass_line 且 <= 100）的原始分数列表。
raw_scores = [95, 42, -5, 78, 105, 60, 88]
def evaluate_scores(scores:list[int],pass_socre:int=60)->list[str]:
    res_tuple=[]
    for items in scores:
        if 0<=items<=100:
            if items>=90 :
             status ="优秀"
            elif items>=pass_socre:
                status ="及格"
            else:
                status ="不及格"
            res_tuple.append(f"成绩'{items},'等级':{status}")
    return res_tuple
for result_text in evaluate_scores(raw_scores):
    print(result_text)
filter_scores = [p for p in raw_scores if 60<=p<=100]
print(filter_scores)

