"""Day 03 测试：运算符与布尔逻辑

运行校验：
    python3 check_quiz.py 3
"""

# ============================================================================
# Part A: 代码实操题（自动校验）
# ============================================================================

# Q1: 奇偶判断
# 用取模运算符判断 n1 和 n2 是否为偶数，结果组成二元组 (n1是否为偶数, n2是否为偶数)
n1 = 42
n2 = 17
q1_even_check = None  # TODO


# Q2: 链式比较
# 使用 Python 链式比较（如 0 <= x <= 100）分别判断 score 和 bad_score 是否在 [0, 100] 区间内
score = 85
bad_score = 105
q2_chained_cmp = None  # TODO


# Q3: 成员运算符 in / not in
# 计算二元组：
# 第 1 项：'on' 是否同时出现在 s1 和 s2 中
# 第 2 项：'jargon' 是否“不在” sentence 中
s1 = 'python'
s2 = 'dragon'
sentence = 'I hope this course is not full of jargon'
q3_membership = None  # TODO


# Q4: 真值表（Truthiness）
# 使用 bool(...) 依次判断下方 6 个值的真假，组成 6 元组：
# (0, '', '0', [], [0], None)
q4_truthiness = None  # TODO


# Q5: 逻辑运算符的短路返回值（不要硬编码，直接写表达式或先预测再验证）
# 组成 3 元组，依次为下面 3 个表达式的结果：
# 1) '' or 'default_user'
# 2) 'alice' and 'bob'
# 3) 0 and 'never'
q5_short_circuit = None  # TODO


# Q6: == 与 is 的区别
# 根据下方 a、b、c，计算三元组 (a == b, a is b, a is c)
a = [1, 2, 3]
b = [1, 2, 3]
c = a
q6_is_vs_eq = None  # TODO


# Q7: 计算两点斜率
# 已知两点 (2, 2) 和 (6, 10)，根据公式 (y2 - y1) / (x2 - x1) 计算斜率（float 类型）
x1, y1 = 2, 2
x2, y2 = 6, 10
q7_slope = None  # TODO


# ============================================================================
# Part B: 概念输出题（用自己的话写清楚，证明真正理解）
# ============================================================================

EXPLANATIONS = {
    # E1: == 和 is 有什么本质区别？在 Python 中什么场景最应该使用 is？
    'e1': '',

    # E2: 为什么 bool('0') 和 bool([0]) 都是 True，而 bool('') 和 bool([]) 是 False？
    'e2': '',

    # E3: 为什么 '' or 'default_user' 返回的是 'default_user' 而不是 True？这种特性在写代码时有什么用途？
    'e3': '',
}
