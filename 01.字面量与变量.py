#字面量的写法
from typing import NamedTuple

print(100)#  整数 (int)
print(3.14)#  浮点数/小数 (float)
print (True)#  布尔 (bool)
print(False)#   布尔（bool)
print("hello python")# 字符串（str）
print("-------------")# 字符串（str）
print(None) # 空值 （None Type）

  #布尔类型本质也是属于整数类型 （True -1  ；False-0）
print(True +1 )  #2
print(False-1)   #0


# 变量-----python是动态类型的语言，一个变量是可以存储不同类型的数据（但是项目开发中，推荐变量只存储一个类型的数据）
num = 1114.1
print(num)

num = num + 1
print(num)

num = "ok"
print(num)

a =True
print(a)


# 案例
base = 20.7

#ai练习
name = 'hu'
age = 35
price = 1495
print(name)
print(age + 1)
print(price * 2)

