"""Day 02 测试：变量、内置函数与类型转换

运行校验：
    python3 check_quiz.py 2
"""

# ============================================================================
# Part A: 代码实操题（自动校验）
# ============================================================================

# Q1: 一行声明多个变量
# 在一行中把 'Python', 3, True 分别赋值给 lang, version, is_fun
# TODO: 在下方补齐一行多重赋值
lang, version, is_fun = None, None, None
q1_multi_assign = (lang, version, is_fun)


# Q2: 浮点字符串转整数（截断小数）
# 已知 price_text = '19.8'，不能直接 int(price_text)，请正确将其转为整数 19
price_text = '19.8'
q2_str_to_int = None  # TODO


# Q3: 浮点字符串转四舍五入后的整数
# 利用 price_text，将其转为浮点数后再用内置函数四舍五入为整数 20
q3_round_value = None  # TODO


# Q4: 常用聚合内置函数
# 利用 min / max / sum / len 计算 nums 的统计字典：
# 键名固定为: 'min', 'max', 'sum', 'count', 'avg'（avg 为 sum / count，float 类型）
nums = [12, 5, 28, 3, 17]
q4_stats = None  # TODO


# Q5: 字符串转字符列表
# 使用 list() 将 word 转为单字符列表 ['C', 'o', 'd', 'e']
word = 'Code'
q5_str_to_chars = None  # TODO


# Q6: 判断合法的 Python 变量名
# 从下方候选名中挑出所有合法的变量名，按原顺序放入列表中：
# 候选：['first_name', '2nd_day', 'user-name', '_private', 'class', 'age2']
q6_valid_names = None  # TODO


# Q7: 计算圆的面积并保留 2 位小数
# 公式：pi * radius ** 2，并用 round(..., 2) 保留两位小数
radius = 30
pi = 3.14159
q7_circle_area = None  # TODO


# ============================================================================
# Part B: 概念输出题（用自己的话写清楚，证明真正理解）
# ============================================================================

EXPLANATIONS = {
    # E1: 为什么 int('19.8') 会报 ValueError，而 int(float('19.8')) 可以？int(19.8) 和 round(19.8) 区别是什么？
    'e1': '',

    # E2: 为什么不要把变量命名为 list、str 或 sum？如果不小心写了 sum = 10 会引发什么问题？
    'e2': '',

    # E3: input() 函数的返回值永远是什么类型？如果想用用户输入的年龄做加法，必须先做什么？
    'e3': '',
}
