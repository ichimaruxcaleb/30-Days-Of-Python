"""Day 06 测试：元组、不可变性、解包与哈希键

运行校验：
    python3 check_quiz.py 6
"""

# ============================================================================
# Part A: 代码实操题（自动校验）
# ============================================================================

# Q1: 创建单元素元组
# 创建一个只包含字符串 'Python' 的元组（注意类型必须是 tuple，不是 str！）
q1_single_tuple = None  # TODO


# Q2: 元组拼接与重复
# 1. 将 sisters、brothers 和 ('Dad', 'Mom') 依次拼接为 q2_family
# 2. 使用 * 运算符将单元素元组 ('ha',) 重复 3 次得到 q2_laugh
sisters = ('Anna', 'Elsa')
brothers = ('Tom', 'Jerry')
q2_family = None  # TODO
q2_laugh = None   # TODO


# Q3: 间接“修改”元组（tuple -> list -> tuple）
# 基于 fruits：先转为 list，把 'orange' 改为 'apple'，末尾追加 'grape'，再转回 tuple
fruits = ('banana', 'orange', 'mango', 'lemon')
q3_updated_fruits = None  # TODO


# Q4: 元组解包与变量交换
# 1. 把 food_stuff 解包为：first, second, *middle, last，组成 4 元组赋给 q4_unpacked
# 2. 用一行元组解包交换 x 和 y 的值，然后把 (x, y) 赋给 q4_swapped
food_stuff = ('apple', 'banana', 'carrot', 'onion', 'milk', 'egg')
q4_unpacked = None  # TODO

x, y = 'left', 'right'
# TODO: 用一行交换 x 和 y
q4_swapped = None  # TODO: (x, y)


# Q5: 成员判断与切片
# 对 nordic 计算如下字典：
nordic = ('Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden')
q5_queries = {
    'has_estonia': None,   # TODO: 'Estonia' 是否在 nordic 中
    'has_iceland': None,   # TODO: 'Iceland' 是否在 nordic 中
    'middle_three': None,  # TODO: 中间 3 个国家组成的元组切片
    'last_two': None,      # TODO: 最后 2 个国家组成的元组切片
}


# Q6: 元组作为字典的键
# 创建字典 q6_city_coords，包含两条映射：
#   (39.9, 116.4) -> 'Beijing'
#   (31.2, 121.5) -> 'Shanghai'
# 再通过键 (31.2, 121.5) 取出对应城市赋给 q6_shanghai
q6_city_coords = None  # TODO
q6_shanghai = None     # TODO


# Q7: 元组方法与常用内置函数
# 对 nums = (10, 5, 20, 15, 5) 计算统计字典：
#   'count_5': 5 出现的次数
#   'index_20': 20 首次出现的索引
#   'min': 最小值
#   'max': 最大值
#   'sum': 总和
#   'sorted_tuple': 升序排列后的新【元组】（注意 sorted() 默认返回 list，需转为 tuple！）
nums = (10, 5, 20, 15, 5)
q7_stats = None  # TODO


# ============================================================================
# Part B: 概念输出题（用自己的话写清楚，证明真正理解）
# ============================================================================

EXPLANATIONS = {
    # E1: 为什么 ('apple') 的类型是 str 而不是 tuple？真正决定元组的语法符号是什么？
    'e1': '',

    # E2: 为什么 (31.2, 121.5) 可以作为字典的键，而 [31.2, 121.5] 作为字典的键会报 TypeError？
    'e2': '',

    # E3: 已知 t = (1, [2, 3])，执行 t[1].append(4) 会报错吗？这是否违背了“元组不可变”？请解释原因。
    'e3': '',
}
