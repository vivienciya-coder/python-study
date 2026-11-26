
#函数的定义与类型注解 （def & type hints）
#1. 基本定义 def 生命函数 定义一个函数 ： 表明类型 -> 返回类型
# 应用场景：封装任何可重复业务逻辑的时候必须使用写工程代码建议全部加上类型注解
def calc_discount(price:float,discount:float = 0.8)->float:
    final_price = price*discount
    return round(final_price,2)
#写到这里就是定义一个打折的函数 打折力度是默认是8折 输入原价 输出打折后的价格
#调用
print(calc_discount(500))
# 制定参数数值
print(calc_discount(500,discount=0.2))

#默写
def calc_discount2(price:float,discount:float=0.2)->float:
    final_price = price*discount
    return round(final_price,2)
print(calc_discount2(500))
print(calc_discount2(500,discount=0.3))