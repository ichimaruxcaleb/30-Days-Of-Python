"""Day 04 测试：字符串、切片、格式化与常用方法

运行校验：
    python3 check_quiz.py 4
"""

# ============================================================================
# Part A: 代码实操题（自动校验）
# ============================================================================

# Q1: 字符串切片全家桶
# 仅使用切片操作对 lang = 'Python30Days' 提取以下字段：
lang = 'Python30Days'
q1_slice_ops = {
    'first_six': None,     # TODO: 'Python'
    'last_four': None,     # TODO: 'Days'
    'digits': None,        # TODO: '30'
    'reversed': None,      # TODO: 完整反转后的字符串
    'every_second': None,  # TODO: 从头到尾步长为 2 取字符
}


# Q2: 清洗并规范化标题
# 将 raw_title 去除首尾空白，并转为每个单词首字母大写的规范标题：'Thirty Days Of Python'
raw_title = '   thirty DAYS of python   '
q2_clean_title = None  # TODO


# Q3: 拆分与重新拼接（split + join）
# 将 csv_line 按 ', ' 拆分，再用 ' | ' 拼接为 'HTML | CSS | JS | Python'
csv_line = 'HTML, CSS, JS, Python'
q3_rejoined = None  # TODO


# Q4: f-string 格式化（含小数精度）
# 使用 f-string 生成精确结果：'3 x Coffee = $13.50'（金额需由 qty * unit_price 算出并保留 2 位小数）
item = 'Coffee'
qty = 3
unit_price = 4.5
q4_receipt = None  # TODO


# Q5: 查找与计数（find / rfind / count）
# 对 sentence 计算 4 元组：
# (第一次出现 'because' 的索引, 最后一次出现 'because' 的索引, 'because' 出现次数, 查找 'python' 的返回值)
sentence = 'You cannot end a sentence with because because because is a conjunction'
q5_find_and_count = None  # TODO


# Q6: 提取首字母缩写（不使用循环）
# 将 phrase = 'Coding For All' 用 split() 拆开后，取每个单词首字母拼成 'CFA'
phrase = 'Coding For All'
q6_acronym = None  # TODO


# Q7: 前后缀检查与替换
# 对 filename 计算 3 元组：
# (是否以 'report_' 开头, 是否以 '.py' 结尾, 把 '.py' 替换为 '.md' 后的新文件名)
filename = 'report_2026_final.py'
q7_prefix_suffix = None  # TODO


# ============================================================================
# Part B: 概念输出题（用自己的话写清楚，证明真正理解）
# ============================================================================

EXPLANATIONS = {
    # E1: 为什么执行 s = 'hello'; s.upper() 后，s 的值依然是 'hello'？这体现了字符串的什么特性？
    'e1': '',

    # E2: s.find('x') 和 s.index('x') 在找不到子串时的行为有什么区别？你平时会优先选哪个，为什么？
    'e2': '',

    # E3: 已知 s = 'Python'，为什么 s[0:100] 不会报错，而 s[100] 会报 IndexError？
    'e3': '',
}
