# Day 05 概念输出题自检要点

> 建议先独立在 [`day_05_quiz.py`](./day_05_quiz.py) 的 `EXPLANATIONS` 中作答，再核对以下关键点。

## E1：为什么 `nums.sort()` 返回 `None`？`sort()` vs `sorted()`
- Python 的设计约定是：**原地修改（in-place）的方法通常返回 `None`**（如 `list.sort()`、`list.reverse()`、`list.append()`），提醒调用者它改动了原对象而非生成新对象。
- 当你需要保留原列表不变、拿到一个排序后的新列表（或要对元组等其他可迭代对象排序）时，用 `sorted(nums)`；当数据量大且允许原地改列表、想省内存时，用 `nums.sort()`。

## E2：`b = a` 导致的别名污染与避免方式
- `b = a` 并没有复制列表，只是让 `b` 和 `a` **指向内存中同一个列表对象**；因此执行 `b.append(4)` 后，`a` 也会多出 `4`。
- 避免方式：使用浅拷贝创建新列表，如 `b = a.copy()`、`b = a[:]` 或 `b = list(a)`（如果列表内部还嵌套了可变对象，则后续会学到 `copy.deepcopy()`）。

## E3：为什么 `fruits[len(fruits)]` 会报 `IndexError`
- Python 列表从 **`0`** 开始编号，长度为 `n` 的非空列表，有效正索引范围是 **`0` 到 `n - 1`**（负索引为 `-n` 到 `-1`）。
- 最后一个元素的索引是 `len(fruits) - 1`（或直接用 `fruits[-1]`），`len(fruits)` 刚好越界 1 位。
