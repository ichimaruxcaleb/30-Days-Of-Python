# Day 04 - 字符串（Strings）

- **日期**：YYYY-MM-DD
- **对应教程**：[中文](./04_strings.md) | [English](../English/04_strings.md)
- **练习代码**：[day_4.py](./day_4.py)
- **对应测试**：[day_04_quiz.py](./day_04_quiz.py)（自检要点：[day_04_rubric.md](./day_04_rubric.md)）

## 1. 核心知识掌握清单

- [ ] 单/双/三引号与转义字符（`\n` `\t` `\\` `\"`）
- [ ] 三种格式化方式：`%`、`.format()`、`f-string`（以及保留小数如 `{x:.2f}`）
- [ ] 索引、负索引与切片 `s[start:end:step]`（含反转 `s[::-1]`）
- [ ] 字符串不可变性（所有方法都返回新字符串）
- [ ] 常用方法：`strip` `split` `join` `replace` `find` / `index` `count` `startswith` / `endswith` `upper` / `lower` / `title` / `capitalize`

## 2. 费曼输出（用自己的话回答）

1. **切片 `s[start:end:step]` 的边界规则是什么（左闭右开）？为什么 `s[::-1]` 能反转字符串？**
   > 

2. **`s.find('x')` 和 `s.index('x')` 在找不到目标时有什么区别？实战中各适合什么场景？**
   > 

3. **为什么说“字符串是不可变的”？调用 `s.upper()` 后原变量 `s` 会变吗？**
   > 

4. **`','.join(['a', 'b', 'c'])` 为什么是调用分隔符的 `.join()` 而不是列表的 `.join()`？**
   > 

## 3. 易错点 / 与 JS/TS 的差异

- （提示：可记录 JS `arr.join(',')` vs Python `','.join(arr)`、`f"{val:.2f}"` vs 模板字符串、切片越界不报错但单索引越界报 `IndexError`）
- 

## 4. 常用速查片段

```python
# 写下最值得记住的 2-5 行用法
```

## 5. 今日收获与待解疑问

- **一句话总结**：
- **还没完全搞懂的问题**：
