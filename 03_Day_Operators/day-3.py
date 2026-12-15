# Python 中的算术运算
# 整数

print('加法: ', 1 + 2)
print('减法: ', 2 - 1)
print('乘法: ', 2 * 3)
# Python 中的除法会返回浮点数
print('除法: ', 4 / 2)
print('除法: ', 6 / 2)
print('除法: ', 7 / 2)
# 返回不带小数部分（即不带余数）的整数商
print('整除（不带余数）: ', 7 // 2)
print('取模（求余数）: ', 3 % 2)                     # 返回余数
print('整除（不带余数）: ', 7 // 3)
print('幂运算: ', 3 ** 2)                           # 表示 3 * 3

# 浮点数
print('浮点数，圆周率 PI:', 3.14)
print('浮点数，重力加速度:', 9.81)

# 复数
print('复数: ', 1+1j)
print('复数相乘: ', (1+1j) * (1-1j))

# 先在顶部声明变量

a = 3  # a 是变量名，3 是整数数据类型
b = 2  # b 是变量名，2 是整数数据类型

# 进行算术运算并将结果赋值给变量
total = a + b
diff = a - b
product = a * b
division = a / b
remainder = a % b
floor_division = a // b
exponential = a ** b

# 本可以用 sum 代替 total，但 sum 是内置函数，应尽量避免覆盖内置函数
print(total)  # 如果打印时不加文字说明，就很难看出结果是从哪里来的
print('a + b = ', total)
print('a - b = ', diff)
print('a * b = ', product)
print('a / b = ', division)
print('a % b = ', remainder)
print('a // b = ', floor_division)
print('a ** b = ', exponential)

# 声明变量并将它们组织在一起
num_one = 3
num_two = 4

# 算术运算
total = num_one + num_two
diff = num_two - num_one
product = num_one * num_two
div = num_two / num_two
remainder = num_two % num_one

# 带标签打印结果
print('总和: ', total)
print('差值: ', diff)
print('乘积: ', product)
print('除法: ', div)
print('余数: ', remainder)


# 计算圆的面积
radius = 10                                 # 圆的半径
# 两个 * 号表示指数或幂运算
area_of_circle = 3.14 * radius ** 2
print('圆的面积:', area_of_circle)

# 计算矩形的面积
length = 10
width = 20
area_of_rectangle = length * width
print('矩形的面积:', area_of_rectangle)

# 计算物体的重量
mass = 75
gravity = 9.81
weight = mass * gravity
print(weight, 'N')

print(3 > 2)     # True，因为 3 大于 2
print(3 >= 2)    # True，因为 3 大于 2
print(3 < 2)     # False，因为 3 大于 2
print(2 < 3)     # True，因为 2 小于 3
print(2 <= 3)    # True，因为 2 小于 3
print(3 == 2)    # False，因为 3 不等于 2
print(3 != 2)    # True，因为 3 不等于 2
print(len('mango') == len('avocado'))  # False
print(len('mango') != len('avocado'))  # True
print(len('mango') < len('avocado'))   # True
print(len('milk') != len('meat'))      # False
print(len('milk') == len('meat'))      # True
print(len('tomato') == len('potato'))  # True
print(len('python') > len('dragon'))   # False

# 布尔值比较
print('True == True: ', True == True)
print('True == False: ', True == False)
print('False == False:', False == False)
print('True and True: ', True and True)
print('True or False:', True or False)

# 另一种比较方式
# True - 因为两者的值相同
# 不建议再使用 is，因为最新版本is是比较两个对象的应用引用地址是否相同
print('1 is 1', 1 is 1)
print('1 is not 2', 1 is not 2)           # True - 因为 1 不是 2
print('A in Asabeneh', 'A' in 'Asabeneh')  # True - 字符串中包含 A
print('B in Asabeneh', 'B' in 'Asabeneh')  # False - 字符串中没有大写的 B
# True - 因为 'coding for all' 中包含单词 'coding'
print('coding' in 'coding for all')
print('a in an:', 'a' in 'an')      # True
print('4 is 2 ** 2:', 4 is 2 ** 2)   # True

print(3 > 2 and 4 > 3)  # True - 因为两个条件都为真
print(3 > 2 and 4 < 3)  # False - 因为第二个条件为假
print(3 < 2 and 4 < 3)  # False - 因为两个条件都为假
print(3 > 2 or 4 > 3)  # True - 因为两个条件都为真
print(3 > 2 or 4 < 3)  # True - 因为其中一个条件为真
print(3 < 2 or 4 < 3)  # False - 因为两个条件都为假
print(not 3 > 2)     # False - 因为 3 > 2 为真，not True 的结果为 False
print(not True)      # False - 取反，not 运算符将 True 变为 False
print(not False)     # True
print(not not True)  # True
print(not not False)  # False
