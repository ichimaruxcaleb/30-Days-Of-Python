"""Day 05 测试：列表、可变性、解包、拷贝与排序

运行校验：
    python3 check_quiz.py 5
"""

# ============================================================================
# Part A: 代码实操题（自动校验）
# ============================================================================

# Q1: 索引与切片
# 对 techs 提取以下字段（尽量用索引/切片表达式，不要硬编码）：
techs = ['HTML', 'CSS', 'JS', 'TS', 'React', 'Vue', 'Python']
q1_indexing = {
    'first': None,     # TODO: 第一个元素
    'middle': None,    # TODO: 正中间元素（提示：len(techs) // 2）
    'last': None,      # TODO: 最后一个元素（负索引）
    'frontend': None,  # TODO: 前 4 个元素组成的切片
    'last_two': None,  # TODO: 最后 2 个元素组成的切片
}


# Q2: 列表解包（Unpacking + *星号表达式）
# 用一行解包语句把 countries 拆为：first_c, second_c, *rest_c, last_c
countries = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway']
# TODO: 在下方补齐解包语句
first_c, second_c, rest_c, last_c = None, None, None, None
q2_unpacking = (first_c, second_c, rest_c, last_c)


# Q3: 列表原地修改流水线（append / insert / remove / pop）
# 对下方 q3_cart 依次执行 4 步原地操作：
#   1. 末尾追加 'lemon'
#   2. 在索引 1 的位置插入 'orange'
#   3. 移除元素 'banana'
#   4. 弹出最后一个元素并保存到 q3_popped
q3_cart = ['apple', 'banana', 'mango']
q3_popped = None
# TODO: 在此处对 q3_cart 执行上述 4 步操作


# Q4: append vs extend
# 对 base_a 调用 append([3, 4])，对 base_b 调用 extend([3, 4])
base_a = [1, 2]
base_b = [1, 2]
# TODO: 在此处分别调用 append 和 extend
q4_append_vs_extend = (base_a, base_b)


# Q5: 安全复制（避免别名污染原列表）
# 复制 original 到 q5_copied，再将 q5_copied[0] 改为 999
# 要求：修改后 original 必须仍然保持为 [10, 20, 30]，且 q5_copied 与 original 不是同一对象
original = [10, 20, 30]
q5_copied = None  # TODO: 复制 original 并修改第 0 项为 999


# Q6: sorted() vs sort() 与中位数计算
# 要求：不要修改原列表 ages！
#   1. q6_sorted_asc: 升序新列表
#   2. q6_sorted_desc: 降序新列表
#   3. q6_median: 排序后列表的中位数（10 个元素，取中间两项平均，float 类型）
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
q6_sorted_asc = None   # TODO
q6_sorted_desc = None  # TODO
q6_median = None       # TODO


# Q7: 计数与定位索引
# 对 tags 计算二元组：(元素 'py' 出现的次数, 元素 'ts' 首次出现的索引)
tags = ['py', 'js', 'py', 'ts', 'py', 'go']
q7_count_and_index = None  # TODO


# ============================================================================
# Part B: 概念输出题（用自己的话写清楚，证明真正理解）
# ============================================================================

EXPLANATIONS = {
    # E1: 为什么 res = nums.sort() 之后 res 的值是 None？sort() 和 sorted() 各自适合什么场景？
    'e1': '',

    # E2: 如果 a = [1, 2, 3]，写 b = a 然后 b.append(4)，a 会发生什么变化？为什么？怎么避免？
    'e2': '',

    # E3: 为什么 fruits[len(fruits)] = 'lime' 会报 IndexError？长度为 n 的非空列表有效正索引范围是多少？
    'e3': '',
}
