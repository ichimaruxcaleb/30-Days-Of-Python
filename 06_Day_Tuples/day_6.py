# 元组不可变，修改元素需先转为列表(例如 str, int, tuple)
# 数组内元素可变

# 创建空元组
empty_tuple = ()
# 或使用 tuple() 构造函数
empty_tuple = tuple()
print('空元组:', empty_tuple)
print('空元组长度:', len(empty_tuple))  # 0

# 创建带初始值的元组
fruits = ('banana', 'orange', 'mango', 'lemon')
vegetables = ('Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot')
print('水果:', fruits)
print('水果数量:', len(fruits))
print('蔬菜:', vegetables)
print('蔬菜数量:', len(vegetables))

# 通过正索引访问元组元素
fruits = ('banana', 'orange', 'mango', 'lemon')
first_fruit = fruits[0]
second_fruit = fruits[1]
last_index = len(fruits) - 1
last_fruit = fruits[last_index]
print(first_fruit)   # banana
print(second_fruit)  # orange
print(last_fruit)    # lemon

# 通过负索引访问元组元素（-1 表示最后一个元素）
fruits = ('banana', 'orange', 'mango', 'lemon')
first_fruit = fruits[-4]
second_fruit = fruits[-3]
last_fruit = fruits[-1]
print(first_fruit)   # banana
print(second_fruit)  # orange
print(last_fruit)    # lemon

# 元组切片（正索引范围）
fruits = ('banana', 'orange', 'mango', 'lemon')
all_fruits = fruits[0:4]          # 返回所有元素
all_fruits = fruits[0:]           # 不指定结束索引时切到末尾，返回所有元素
orange_mango = fruits[1:3]        # 不包含结束索引 3 对应的元素
orange_to_the_rest = fruits[1:]   # 从索引 1 到末尾
print('全部水果:', all_fruits)
print('中间两个水果:', orange_mango)
print('从第二个开始到末尾:', orange_to_the_rest)

# 元组切片（负索引范围）
fruits = ('banana', 'orange', 'mango', 'lemon')
all_fruits = fruits[-4:]          # 返回所有元素
orange_mango = fruits[-3:-1]      # 不包含结束索引 -1 对应的元素
orange_to_the_rest = fruits[-3:]  # 从倒数第三个到末尾
print('全部水果（负索引）:', all_fruits)
print('中间两个水果（负索引）:', orange_mango)
print('从倒数第三个到末尾:', orange_to_the_rest)

# 元组与列表互转（元组不可变，修改元素需先转为列表）
fruits = ('banana', 'orange', 'mango', 'lemon')
fruits = list(fruits)
fruits[0] = 'apple'
print('转为列表并修改后:', fruits)  # ['apple', 'orange', 'mango', 'lemon']
fruits = tuple(fruits)
print('转回元组后:', fruits)        # ('apple', 'orange', 'mango', 'lemon')

# 检查元素是否存在于元组中
fruits = ('banana', 'orange', 'mango', 'lemon')
print('orange 是否在元组中:', 'orange' in fruits)  # True
print('apple 是否在元组中:', 'apple' in fruits)    # False
# 元组不支持直接修改元素，下面这行会报错：
# fruits[0] = 'apple'  # TypeError: 'tuple' object does not support item assignment

# 拼接元组（使用 + 运算符）
fruits = ('banana', 'orange', 'mango', 'lemon')
vegetables = ('Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot')
fruits_and_vegetables = fruits + vegetables
print('水果和蔬菜:', fruits_and_vegetables)

# 元组常用方法：count() 与 index()
fruits = ('banana', 'orange', 'mango', 'lemon', 'orange')
print('orange 出现次数:', fruits.count('orange'))  # 2
print('mango 的索引:', fruits.index('mango'))      # 2

# 单元素元组（必须带逗号，否则会被当成普通值）
single_item = ('apple',)
not_a_tuple = ('apple')
print('单元素元组类型:', type(single_item))  # <class 'tuple'>
print('不带逗号的类型:', type(not_a_tuple))  # <class 'str'>

# 重复元组（使用 * 运算符）
repeated = ('a',) * 3
print('重复元组:', repeated)  # ('a', 'a', 'a')

# 常用内置函数：max / min / sum / sorted / any / all
numbers = (10, 5, 20, 15)
print('最大值:', max(numbers))       # 20
print('最小值:', min(numbers))       # 5
print('总和:', sum(numbers))         # 50
print('排序后（返回新列表）:', sorted(numbers))  # [5, 10, 15, 20]
print('是否有任意真值:', any((0, '', 1)))        # True
print('是否全部为真值:', all((1, 'hi', True)))   # True

# 元组解包（Unpacking）
fruits = ('banana', 'orange', 'mango', 'lemon')
first, second, *rest = fruits
print('解包:', first, second, rest)  # banana orange ['mango', 'lemon']

# 使用元组解包交换变量
a, b = 1, 2
a, b = b, a
print('交换后:', a, b)  # 2 1

# 元组可作为字典的键（列表不可作为字典的键）
locations = {
    (39.9, 116.4): '北京',
    (31.2, 121.5): '上海',
}
print('坐标对应城市:', locations[(39.9, 116.4)])  # 北京

# 删除整个元组（元组不能删除单个元素，只能使用 del 删除整个元组）
fruits = ('banana', 'orange', 'mango', 'lemon')
del fruits
# 删除后再访问会报错：
# print(fruits)  # NameError: name 'fruits' is not defined
