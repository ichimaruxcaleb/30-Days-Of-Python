
# 单行注释
letter = 'P'                # 字符串可以是单个字符，也可以是一段文本
print(letter)               # P
print(len(letter))          # 1
greeting = 'Hello, World!'  # 字符串可以用单引号或双引号包裹，例如 "Hello, World!"
print(greeting)             # Hello, World!
print(len(greeting))        # 13
sentence = "I hope you are enjoying 30 days of python challenge"
print(sentence)

# 多行字符串
multiline_string = '''I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python.'''
print(multiline_string)
# 另一种写法（使用三个双引号）
multiline_string = """I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python."""
print(multiline_string)

# 字符串拼接
first_name = 'Asabeneh'
last_name = 'Yetayeh'
space = ' '
full_name = first_name + space + last_name
print(full_name)  # Asabeneh Yetayeh
# 使用内置函数 len() 查看字符串长度
print(len(first_name))  # 8
print(len(last_name))   # 7
print(len(first_name) > len(last_name))  # True
print(len(full_name))  # 15

# 解包字符
language = 'Python'
a, b, c, d, e, f = language  # 将字符串序列中的字符依次解包到变量中
print(a)  # P
print(b)  # y
print(c)  # t
print(d)  # h
print(e)  # o
print(f)  # n

# 通过索引访问字符串中的字符
language = 'Python'
first_letter = language[0]
print(first_letter)  # P
second_letter = language[1]
print(second_letter)  # y
last_index = len(language) - 1
last_letter = language[last_index]
print(last_letter)  # n

# 如果想从右侧末尾开始访问，可以使用负索引；-1 表示最后一个字符的索引
language = 'Python'
last_letter = language[-1]
print(last_letter)  # n
second_last = language[-2]
print(second_last)  # o

# 字符串切片

language = 'Python'
# 从索引 0 开始，到索引 3 结束（不包含索引 3）
first_three = language[0:3]
last_three = language[3:6]
print(last_three)  # hon
# 另一种写法
last_three = language[-3:]
print(last_three)   # hon
last_three = language[3:]
print(last_three)   # hon

# 切片时跳过字符（指定步长）
language = 'Python'
pto = language[0:6:2]
print(pto)  # Pto

# 转义字符
print('I hope every one enjoying the python challenge.\nDo you ?')  # \n 表示换行
print('Days\tTopics\tExercises')  # \t 表示制表符（Tab）
print('Day 1\t3\t5')
print('Day 2\t3\t5')
print('Day 3\t3\t5')
print('Day 4\t3\t5')
print('This is a back slash  symbol (\\)')  # \\ 用于输出反斜杠
print('In every programming language it starts with \"Hello, World!\"')  # \" 用于输出双引号

# 字符串常用方法
# capitalize(): 将字符串的第一个字符转换为大写

challenge = 'thirty days of python'
print(challenge.capitalize())  # 'Thirty days of python'

# count(): 返回子字符串在字符串中出现的次数，用法：count(substring, start=.., end=..)

challenge = 'thirty days of python'
print(challenge.count('y'))  # 3
print(challenge.count('y', 7, 14))  # 1
print(challenge.count('th'))  # 2

# endswith(): 检查字符串是否以指定的后缀结尾

challenge = 'thirty days of python'
print(challenge.endswith('on'))   # True
print(challenge.endswith('tion'))  # False

# expandtabs(): 将制表符（\t）替换为空格，默认制表符宽度为 8，可传入宽度参数

challenge = 'thirty\tdays\tof\tpython'
print(challenge.expandtabs())   # 'thirty  days    of      python'
print(challenge.expandtabs(10))  # 'thirty    days      of        python'

# find(): 返回子字符串首次出现的索引（找不到返回 -1）

challenge = 'thirty days of python'
print(challenge.find('y'))  # 5
print(challenge.find('th'))  # 0

# format(): 将字符串格式化为更美观的输出
first_name = 'Asabeneh'
last_name = 'Yetayeh'
job = 'teacher'
country = 'Finland'
sentence = 'I am {} {}. I am a {}. I live in {}.'.format(
    first_name, last_name, job, country)
print(sentence)  # I am Asabeneh Yetayeh. I am a teacher. I live in Finland.

radius = 10
pi = 3.14
area = pi  # 原示例这里注释掉了乘方部分，实际圆面积应为 pi * radius ** 2
result = 'The area of circle with {} is {}'.format(str(radius), str(area))
print(result)  # The area of circle with 10 is 3.14

# index(): 返回子字符串的索引（找不到会报错；注：下方原代码调用的是 find）
challenge = 'thirty days of python'
print(challenge.find('y'))  # 5
print(challenge.find('th'))  # 0

# isalnum(): 检查字符串是否全部由字母和数字组成

challenge = 'ThirtyDaysPython'
print(challenge.isalnum())  # True

challenge = '30DaysPython'
print(challenge.isalnum())  # True

challenge = 'thirty days of python'
print(challenge.isalnum())  # False（包含空格）

challenge = 'thirty days of python 2019'
print(challenge.isalnum())  # False（包含空格）

# isalpha(): 检查字符串是否全部由字母组成

challenge = 'thirty days of python'
print(challenge.isalpha())  # False（包含空格，不是纯字母）
num = '123'
print(num.isalpha())      # False

# isdecimal(): 检查是否全部为十进制数字字符（注：下方原代码误写成了 find）

challenge = 'thirty days of python'
print(challenge.find('y'))  # 5
print(challenge.find('th'))  # 0

# isdigit(): 检查是否全部为数字字符

challenge = 'Thirty'
print(challenge.isdigit())  # False
challenge = '30'
print(challenge.isdigit())   # True

# isdecimal(): 检查是否全部为十进制数字字符

num = '10'
print(num.isdecimal())  # True
num = '10.5'
print(num.isdecimal())  # False


# isidentifier(): 检查字符串是否为合法标识符（即是否可以作为合法的变量名）

challenge = '30DaysOfPython'
print(challenge.isidentifier())  # False，因为以数字开头
challenge = 'thirty_days_of_python'
print(challenge.isidentifier())  # True


# islower(): 检查字符串中的所有字母是否都是小写

challenge = 'thirty days of python'
print(challenge.islower())  # True
challenge = 'Thirty days of python'
print(challenge.islower())  # False

# isupper(): 检查字符串中的所有字母是否都是大写

challenge = 'thirty days of python'
print(challenge.isupper())  # False
challenge = 'THIRTY DAYS OF PYTHON'
print(challenge.isupper())  # True


# isnumeric(): 检查是否全部为数值字符

num = '10'
print(num.isnumeric())      # True
print('ten'.isnumeric())    # False

# join(): 使用指定分隔符将序列拼接成一个字符串

web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
result = '#, '.join(web_tech)
print(result)  # 'HTML#, CSS#, JavaScript#, React'

# strip(): 移除字符串开头和结尾指定的字符（默认移除空白字符）

challenge = ' thirty days of python '
print(challenge.strip('y'))  # ' thirty days of python '（首尾不是 'y'，所以没有移除）

# replace(): 替换字符串中的子字符串

challenge = 'thirty days of python'
print(challenge.replace('python', 'coding'))  # 'thirty days of coding'

# split(): 从左到右按分隔符拆分字符串（默认按空白字符拆分）

challenge = 'thirty days of python'
print(challenge.split())  # ['thirty', 'days', 'of', 'python']

# title(): 将字符串转换为标题格式（每个单词首字母大写）

challenge = 'thirty days of python'
print(challenge.title())  # Thirty Days Of Python

# swapcase(): 将字符串中的大写字母转为小写，小写字母转为大写

challenge = 'thirty days of python'
print(challenge.swapcase())   # THIRTY DAYS OF PYTHON
challenge = 'Thirty Days Of Python'
print(challenge.swapcase())  # tHIRTY dAYS oF pYTHON

# startswith(): 检查字符串是否以指定的前缀开头

challenge = 'thirty days of python'
print(challenge.startswith('thirty'))  # True
challenge = '30 days of python'
print(challenge.startswith('thirty'))  # False
