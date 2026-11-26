# 条件分支 if elif else  与pass占位
## if elif else     and or not 作为连接词
score = 100
is_cheated = False
if  score>=90 and not is_cheated:
    print("非常优秀")
elif score>=80 and not is_cheated:
    print("优秀")
elif score>=60 and not is_cheated:
    print("及格")
else:
    print("不及格")