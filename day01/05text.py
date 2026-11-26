#元组 tuple 与序列解包 unpaking
# 基本解释 tuple （）不可变有序序列  序列解包将容器内的元素按顺序一次性复制给多个变量 
#具体使用场景 函数需要返回类型的结果 切不希望后续被意外修改的时候
def get_status(numbers:list[int])->tuple[int,int]:
    return min(numbers), max(numbers)
numbers_List = [20,50,60,70,80,90,500,100000,1,0]
res_tuple = get_status(numbers_List)
print(res_tuple)
# 序列解包
minN,maxN = get_status(numbers_List)
print(f"最小值{minN}，最大值{maxN}")