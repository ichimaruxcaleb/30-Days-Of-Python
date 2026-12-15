# Day 05 - 列表（Lists）

- **日期**：YYYY-MM-DD
- **对应教程**：[中文](./05_lists.md) | [English](../English/05_lists.md)
- **练习代码**：[day_5.py](./day_5.py)
- **对应测试**：[day_05_quiz.py](./day_05_quiz.py)（自检要点：[day_05_rubric.md](./day_05_rubric.md)）

## 1. 核心知识掌握清单

- [ ] 创建列表、正负索引与切片（注意最后一个索引是 `len(lst) - 1`）
- [ ] 列表解包与星号表达式（`first, *middle, last = items`）
- [ ] 增：`append()` vs `extend()` vs `insert()`
- [ ] 删：`remove()` vs `pop()` vs `del` vs `clear()`
- [ ] 改与查：索引赋值、`in`、`count()`、`index()`
- [ ] 复制与排序：`copy()` / `[:]` 浅拷贝，`list.sort()` vs `sorted(list)`，`reverse()`

## 2. 费曼输出（用自己的话回答）

1. **`a.append([4, 5])` 和 `a.extend([4, 5])` 的结果区别是什么？**
   > 

2. **`nums.sort()` 和 `sorted(nums)` 有什么区别？为什么 `res = nums.sort()` 得到的是 `None`？**
   > 

3. **`b = a` 和 `b = a.copy()` 有什么区别？修改 `b[0]` 对 `a` 分别有什么影响？**
   > 

4. **`remove(x)`、`pop(i)`、`del lst[i]` 三种删除方式各按什么定位元素、有无返回值？**
   > 

## 3. 易错点 / 与 JS/TS 的差异

- （提示：可记录 `lst[len(lst)]` 会 `IndexError`、`sort()/reverse()` 原地修改返回 `None`、`append` 对应 JS `push`、`pop(0)` 对应 `shift`）
- 

## 4. 常用速查片段

```python
# 写下最值得记住的 2-5 行用法
```

## 5. 今日收获与待解疑问

- **一句话总结**：
- **还没完全搞懂的问题**：
