#!/usr/bin/env python3
"""每日自测自动校验器（Day 01 - Day 06）。

用法：
    python3 check_quiz.py 1          # 校验第 1 天
    python3 check_quiz.py 1 2 3      # 校验指定多天
    python3 check_quiz.py all        # 校验全部已上线天数并输出总览
"""

from __future__ import annotations

import importlib.util
import io
import math
import sys

sys.dont_write_bytecode = True
from contextlib import redirect_stdout
from pathlib import Path
from types import ModuleType
from typing import Any, Callable

REPO_ROOT = Path(__file__).resolve().parent
MIN_EXPLANATION_LEN = 10

DAY_DIRS: dict[int, str] = {
    1: "01_Day_Introduction",
    2: "02_Day_Variables_builtin_functions",
    3: "03_Day_Operators",
    4: "04_Day_Strings",
    5: "05_Day_Lists",
    6: "06_Day_Tuples",
}


def strict_equal(actual: Any, expected: Any) -> bool:
    """递归比较值与精确类型（防止 1 == True 或 1 == 1.0 误判通过）。"""
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, float):
        return math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-9)
    if isinstance(expected, (list, tuple)):
        return len(actual) == len(expected) and all(
            strict_equal(a, e) for a, e in zip(actual, expected)
        )
    if isinstance(expected, dict):
        if len(actual) != len(expected):
            return False
        for k, v in expected.items():
            matched = False
            for ak, av in actual.items():
                if strict_equal(ak, k) and strict_equal(av, v):
                    matched = True
                    break
            if not matched:
                return False
        return True
    if isinstance(expected, set):
        return actual == expected and all(
            any(strict_equal(a, e) for e in expected) for a in actual
        )
    return actual == expected


def is_unanswered(val: Any) -> bool:
    """判断题目是否尚未作答（默认占位值）。"""
    if val is None:
        return True
    if isinstance(val, dict) and val and all(v is None for v in val.values()):
        return True
    if isinstance(val, tuple) and val and all(v is None for v in val):
        return True
    return False


def load_quiz_module(day: int) -> tuple[ModuleType | None, str | None]:
    folder = DAY_DIRS[day]
    quiz_path = REPO_ROOT / folder / f"day_{day:02d}_quiz.py"
    if not quiz_path.exists():
        return None, f"未找到测试文件: {folder}/{quiz_path.name}"

    spec = importlib.util.spec_from_file_location(f"day_{day:02d}_quiz", quiz_path)
    if spec is None or spec.loader is None:
        return None, f"无法加载模块: {folder}/{quiz_path.name}"

    module = importlib.util.module_from_spec(spec)
    buf = io.StringIO()
    try:
        with redirect_stdout(buf):
            spec.loader.exec_module(module)
    except Exception as exc:  # noqa: BLE001 - 展示用户答题脚本的运行时错误
        return None, f"执行 {folder}/{quiz_path.name} 时报错: {type(exc).__name__}: {exc}"
    return module, None


def check_attr(
    mod: ModuleType,
    name: str,
    expected: Any,
    hint: str,
) -> tuple[str, str]:
    if not hasattr(mod, name):
        return "FAIL", f"缺少变量 `{name}`（请勿删除题目预设变量名）"
    actual = getattr(mod, name)
    if is_unanswered(actual):
        return "TODO", "尚未作答"
    if strict_equal(actual, expected):
        return "PASS", "通过"
    if type(actual) is not type(expected):
        return (
            "FAIL",
            f"类型不匹配：期望 `{type(expected).__name__}`，实际得到 `{type(actual).__name__}`（提示：{hint}）",
        )
    return "FAIL", f"结果不正确：实际得到 {actual!r}（提示：{hint}）"


def check_day_01(mod: ModuleType) -> list[tuple[str, str, str]]:
    return [
        ("Q1 负数整除", *check_attr(mod, "q1_floor_div", -4, "使用 `-7 // 2`，注意整除向下取整")),
        ("Q2 幂运算与除法", *check_attr(mod, "q2_div_and_pow", 9.0, "使用 `(base ** exp) / 9`，普通 `/` 返回 float")),
        ("Q3 欧氏距离平方", *check_attr(mod, "q3_euclidean_dist_sq", 89, "`(x2 - x1) ** 2 + (y2 - y1) ** 2`")),
        (
            "Q4 基础类型识别",
            *check_attr(
                mod,
                "q4_types_map",
                {
                    "int": int,
                    "float": float,
                    "complex": complex,
                    "str": str,
                    "bool": bool,
                    "list": list,
                    "tuple": tuple,
                    "set": set,
                    "dict": dict,
                },
                "逐个用 `type(...)` 填入，注意 `{9.8, 3.14, 2.7}` 是 set 不是 tuple",
            ),
        ),
        (
            "Q5 四种空容器",
            *check_attr(
                mod,
                "q5_empty_containers",
                ([], (), {}, set()),
                "顺序为 `(空列表, 空元组, 空字典, 空集合)`，空集合必须写 `set()`",
            ),
        ),
        ("Q6 秒数换算", *check_attr(mod, "q6_hours_and_rem", (1, 125), "用 `total_seconds // 3600` 和 `total_seconds % 3600`")),
    ]


def check_day_02(mod: ModuleType) -> list[tuple[str, str, str]]:
    return [
        ("Q1 一行多变量赋值", *check_attr(mod, "q1_multi_assign", ("Python", 3, True), "修改 `lang, version, is_fun = 'Python', 3, True`")),
        ("Q2 浮点字符串转整数", *check_attr(mod, "q2_str_to_int", 19, "先 `float(price_text)` 再 `int(...)`")),
        ("Q3 四舍五入为整数", *check_attr(mod, "q3_round_value", 20, "使用 `round(float(price_text))`")),
        (
            "Q4 聚合统计字典",
            *check_attr(
                mod,
                "q4_stats",
                {"min": 3, "max": 28, "sum": 65, "count": 5, "avg": 13.0},
                "使用 `min/max/sum/len` 组成字典，avg 为 `sum(nums) / len(nums)`",
            ),
        ),
        ("Q5 字符串转字符列表", *check_attr(mod, "q5_str_to_chars", ["C", "o", "d", "e"], "使用 `list(word)`")),
        (
            "Q6 合法变量名筛选",
            *check_attr(
                mod,
                "q6_valid_names",
                ["first_name", "_private", "age2"],
                "不能以数字开头、不能含连字符 `-`、不能是保留字 `class`",
            ),
        ),
        ("Q7 圆面积保留两位", *check_attr(mod, "q7_circle_area", 2827.43, "使用 `round(pi * radius ** 2, 2)`")),
    ]


def check_day_03(mod: ModuleType) -> list[tuple[str, str, str]]:
    return [
        ("Q1 奇偶判断", *check_attr(mod, "q1_even_check", (True, False), "使用 `(n1 % 2 == 0, n2 % 2 == 0)`")),
        ("Q2 链式比较", *check_attr(mod, "q2_chained_cmp", (True, False), "使用 `(0 <= score <= 100, 0 <= bad_score <= 100)`")),
        ("Q3 成员运算符", *check_attr(mod, "q3_membership", (True, False), "第 2 项检查 `'jargon' not in sentence`")),
        (
            "Q4 真值表判断",
            *check_attr(
                mod,
                "q4_truthiness",
                (False, False, True, False, True, False),
                "非空字符串 `'0'` 和非空列表 `[0]` 都是 True",
            ),
        ),
        (
            "Q5 短路返回值",
            *check_attr(
                mod,
                "q5_short_circuit",
                ("default_user", "bob", 0),
                "`and`/`or` 返回决定结果的那一侧操作数本身，而不一定是 bool",
            ),
        ),
        ("Q6 == 与 is 对比", *check_attr(mod, "q6_is_vs_eq", (True, False, True), "`a` 和 `b` 值相等但不是同一对象，`c` 指向 `a`")),
        ("Q7 两点斜率", *check_attr(mod, "q7_slope", 2.0, "使用 `(y2 - y1) / (x2 - x1)`，返回 float")),
    ]


def check_day_04(mod: ModuleType) -> list[tuple[str, str, str]]:
    return [
        (
            "Q1 切片全家桶",
            *check_attr(
                mod,
                "q1_slice_ops",
                {
                    "first_six": "Python",
                    "last_four": "Days",
                    "digits": "30",
                    "reversed": "syaD03nohtyP",
                    "every_second": "Pto3Dy",
                },
                "使用 `lang[:6]`、`lang[-4:]`、`lang[6:8]`、`lang[::-1]`、`lang[::2]`",
            ),
        ),
        ("Q2 清洗规范标题", *check_attr(mod, "q2_clean_title", "Thirty Days Of Python", "组合 `.strip().lower().title()`")),
        ("Q3 拆分与拼接", *check_attr(mod, "q3_rejoined", "HTML | CSS | JS | Python", "先 `csv_line.split(', ')`，再用 `' | '.join(...)`")),
        ("Q4 f-string 格式化", *check_attr(mod, "q4_receipt", "3 x Coffee = $13.50", "使用 `f'{qty} x {item} = ${qty * unit_price:.2f}'`")),
        ("Q5 查找与计数", *check_attr(mod, "q5_find_and_count", (31, 47, 3, -1), "依次用 `find`、`rfind`、`count`、`find('python')`")),
        ("Q6 提取首字母缩写", *check_attr(mod, "q6_acronym", "CFA", "拆成单词列表后取 `words[0][0] + words[1][0] + words[2][0]`")),
        (
            "Q7 前后缀与替换",
            *check_attr(
                mod,
                "q7_prefix_suffix",
                (True, True, "report_2026_final.md"),
                "使用 `startswith`、`endswith`、`replace`",
            ),
        ),
    ]


def check_day_05(mod: ModuleType) -> list[tuple[str, str, str]]:
    results: list[tuple[str, str, str]] = [
        (
            "Q1 索引与切片",
            *check_attr(
                mod,
                "q1_indexing",
                {
                    "first": "HTML",
                    "middle": "TS",
                    "last": "Python",
                    "frontend": ["HTML", "CSS", "JS", "TS"],
                    "last_two": ["Vue", "Python"],
                },
                "检查正负索引、中间索引 `len(techs) // 2` 和切片边界",
            ),
        ),
        (
            "Q2 列表解包",
            *check_attr(
                mod,
                "q2_unpacking",
                ("China", "Russia", ["USA", "Finland", "Sweden"], "Norway"),
                "使用 `first_c, second_c, *rest_c, last_c = countries`",
            ),
        ),
    ]

    # Q3: 原地修改流水线
    cart = getattr(mod, "q3_cart", None)
    popped = getattr(mod, "q3_popped", None)
    if cart == ["apple", "banana", "mango"] and popped is None:
        results.append(("Q3 原地修改流水线", "TODO", "尚未作答"))
    elif strict_equal(cart, ["apple", "orange", "mango"]) and strict_equal(popped, "lemon"):
        results.append(("Q3 原地修改流水线", "PASS", "通过"))
    else:
        results.append(
            (
                "Q3 原地修改流水线",
                "FAIL",
                f"当前 q3_cart={cart!r}, q3_popped={popped!r}（请按步骤检查 append/insert/remove/pop 顺序）",
            )
        )

    # Q4: append vs extend
    base_a = getattr(mod, "base_a", None)
    base_b = getattr(mod, "base_b", None)
    q4 = getattr(mod, "q4_append_vs_extend", None)
    if base_a == [1, 2] and base_b == [1, 2]:
        results.append(("Q4 append vs extend", "TODO", "尚未作答"))
    elif strict_equal(q4, ([1, 2, [3, 4]], [1, 2, 3, 4])):
        results.append(("Q4 append vs extend", "PASS", "通过"))
    else:
        results.append(("Q4 append vs extend", "FAIL", f"实际得到 {q4!r}（append 会整体嵌套，extend 会展开追加）"))

    # Q5: 安全复制（验证不污染 original）
    orig = getattr(mod, "original", None)
    copied = getattr(mod, "q5_copied", None)
    if copied is None:
        results.append(("Q5 安全复制", "TODO", "尚未作答"))
    elif not strict_equal(orig, [10, 20, 30]):
        results.append(("Q5 安全复制", "FAIL", f"原列表 `original` 被污染成了 {orig!r}！说明只是赋值了引用，请改用 `.copy()`"))
    elif copied is orig:
        results.append(("Q5 安全复制", "FAIL", "`q5_copied` 和 `original` 指向了同一个列表对象"))
    elif strict_equal(copied, [999, 20, 30]):
        results.append(("Q5 安全复制", "PASS", "通过"))
    else:
        results.append(("Q5 安全复制", "FAIL", f"`q5_copied` 实际得到 {copied!r}（应修改第 0 项为 999）"))

    # Q6: sorted vs sort（验证不修改 ages）
    ages = getattr(mod, "ages", None)
    s_asc = getattr(mod, "q6_sorted_asc", None)
    s_desc = getattr(mod, "q6_sorted_desc", None)
    median = getattr(mod, "q6_median", None)
    expected_orig_ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
    expected_asc = [19, 19, 20, 22, 24, 24, 24, 25, 25, 26]
    expected_desc = list(reversed(expected_asc))
    if s_asc is None and s_desc is None and median is None:
        results.append(("Q6 sorted 与中位数", "TODO", "尚未作答"))
    elif not strict_equal(ages, expected_orig_ages):
        results.append(("Q6 sorted 与中位数", "FAIL", "原列表 `ages` 被修改了！请使用 `sorted(ages)` 而不是 `ages.sort()`"))
    elif strict_equal(s_asc, expected_asc) and strict_equal(s_desc, expected_desc) and strict_equal(median, 24.0):
        results.append(("Q6 sorted 与中位数", "PASS", "通过"))
    else:
        results.append(
            (
                "Q6 sorted 与中位数",
                "FAIL",
                f"asc/desc/median 之一有误（当前 median={median!r}，注意 10 个元素的中位数是第 5、6 项的浮点平均）",
            )
        )

    results.append(("Q7 计数与定位", *check_attr(mod, "q7_count_and_index", (3, 3), "使用 `(tags.count('py'), tags.index('ts'))`")))
    return results


def check_day_06(mod: ModuleType) -> list[tuple[str, str, str]]:
    results: list[tuple[str, str, str]] = [
        ("Q1 单元素元组", *check_attr(mod, "q1_single_tuple", ("Python",), "单元素元组必须带末尾逗号 `('Python',)`")),
    ]

    # Q2: 拼接与重复
    fam = getattr(mod, "q2_family", None)
    laugh = getattr(mod, "q2_laugh", None)
    if fam is None and laugh is None:
        results.append(("Q2 拼接与重复", "TODO", "尚未作答"))
    elif strict_equal(fam, ("Anna", "Elsa", "Tom", "Jerry", "Dad", "Mom")) and strict_equal(laugh, ("ha", "ha", "ha")):
        results.append(("Q2 拼接与重复", "PASS", "通过"))
    else:
        results.append(("Q2 拼接与重复", "FAIL", f"当前 q2_family={fam!r}, q2_laugh={laugh!r}（注意两者类型都应为 tuple）"))

    results.append(
        (
            "Q3 转列表修改再转回",
            *check_attr(
                mod,
                "q3_updated_fruits",
                ("banana", "apple", "mango", "lemon", "grape"),
                "先 `list(fruits)`，修改索引 1 并 `append('grape')`，最后 `tuple(...)`",
            ),
        )
    )

    # Q4: 解包与交换
    unpacked = getattr(mod, "q4_unpacked", None)
    swapped = getattr(mod, "q4_swapped", None)
    expected_unpacked = ("apple", "banana", ["carrot", "onion", "milk"], "egg")
    if unpacked is None and swapped is None:
        results.append(("Q4 解包与交换", "TODO", "尚未作答"))
    elif strict_equal(unpacked, expected_unpacked) and strict_equal(swapped, ("right", "left")):
        results.append(("Q4 解包与交换", "PASS", "通过"))
    else:
        results.append(
            (
                "Q4 解包与交换",
                "FAIL",
                f"当前 q4_unpacked={unpacked!r}, q4_swapped={swapped!r}（注意 `*middle` 解包结果是 list）",
            )
        )

    results.append(
        (
            "Q5 成员判断与切片",
            *check_attr(
                mod,
                "q5_queries",
                {
                    "has_estonia": False,
                    "has_iceland": True,
                    "middle_three": ("Finland", "Iceland", "Norway"),
                    "last_two": ("Norway", "Sweden"),
                },
                "使用 `in` 与切片 `nordic[1:4]`、`nordic[-2:]`",
            ),
        )
    )

    # Q6: 元组作为字典的键
    coords = getattr(mod, "q6_city_coords", None)
    sh = getattr(mod, "q6_shanghai", None)
    expected_coords = {(39.9, 116.4): "Beijing", (31.2, 121.5): "Shanghai"}
    if coords is None and sh is None:
        results.append(("Q6 元组作为字典键", "TODO", "尚未作答"))
    elif strict_equal(coords, expected_coords) and strict_equal(sh, "Shanghai"):
        results.append(("Q6 元组作为字典键", "PASS", "通过"))
    else:
        results.append(("Q6 元组作为字典键", "FAIL", f"当前 q6_city_coords={coords!r}, q6_shanghai={sh!r}"))

    results.append(
        (
            "Q7 方法与内置函数",
            *check_attr(
                mod,
                "q7_stats",
                {
                    "count_5": 2,
                    "index_20": 2,
                    "min": 5,
                    "max": 20,
                    "sum": 55,
                    "sorted_tuple": (5, 5, 10, 15, 20),
                },
                "`sorted(nums)` 返回 list，记得用 `tuple(sorted(nums))` 转成元组",
            ),
        )
    )
    return results


DAY_CHECKERS: dict[int, tuple[str, Callable[[ModuleType], list[tuple[str, str, str]]]]] = {
    1: ("介绍、运算与数据类型", check_day_01),
    2: ("变量、内置函数与类型转换", check_day_02),
    3: ("运算符与布尔逻辑", check_day_03),
    4: ("字符串与常用方法", check_day_04),
    5: ("列表、可变性与排序", check_day_05),
    6: ("元组、解包与哈希键", check_day_06),
}


def check_explanations(mod: ModuleType) -> tuple[int, int, list[tuple[str, str, str]]]:
    exp = getattr(mod, "EXPLANATIONS", None)
    expected_keys = ["e1", "e2", "e3"]
    items: list[tuple[str, str, str]] = []
    done = 0
    if not isinstance(exp, dict):
        return 0, len(expected_keys), [("EXPLANATIONS", "FAIL", "未找到 EXPLANATIONS 字典")]
    for k in expected_keys:
        raw = exp.get(k, "")
        text = raw.strip() if isinstance(raw, str) else ""
        compact_len = len("".join(text.split()))
        if compact_len == 0:
            items.append((k.upper(), "TODO", "尚未填写（请用自己的话输出解释）"))
        elif compact_len < MIN_EXPLANATION_LEN:
            items.append((k.upper(), "FAIL", f"内容过短（当前 {compact_len} 字，建议至少 {MIN_EXPLANATION_LEN} 字把原因讲清楚）"))
        else:
            done += 1
            items.append((k.upper(), "PASS", f"已作答（{compact_len} 字）"))
    return done, len(expected_keys), items


def run_day(day: int) -> tuple[int, int, int, int, bool]:
    title, checker = DAY_CHECKERS[day]
    folder = DAY_DIRS[day]
    print(f"\n{'=' * 64}")
    print(f"Day {day:02d} - {title}  ({folder}/day_{day:02d}_quiz.py)")
    print(f"{'=' * 64}")

    mod, err = load_quiz_module(day)
    if err is not None or mod is None:
        print(f"  [ERROR] {err}")
        return 0, 1, 0, 3, False

    code_results = checker(mod)
    code_pass = sum(1 for _, status, _ in code_results if status == "PASS")
    code_total = len(code_results)

    print("Part A · 代码实操题：")
    for label, status, msg in code_results:
        icon = {"PASS": "✅", "FAIL": "❌", "TODO": "⬜"}[status]
        print(f"  {icon} [{status:4}] {label}: {msg}")

    exp_done, exp_total, exp_results = check_explanations(mod)
    print("\nPart B · 概念输出题：")
    for label, status, msg in exp_results:
        icon = {"PASS": "✅", "FAIL": "❌", "TODO": "⬜"}[status]
        print(f"  {icon} [{status:4}] {label}: {msg}")

    all_passed = (code_pass == code_total) and (exp_done == exp_total)
    verdict = "🎉 全部通过！请对照自检要点核对 Part B 并更新 PROGRESS.md" if all_passed else "📌 未全部完成"
    print(f"\n小计：代码题 {code_pass}/{code_total} 通过 | 概念输出题 {exp_done}/{exp_total} 已答  ->  {verdict}")
    print(f"自检要点：{folder}/day_{day:02d}_rubric.md")
    return code_pass, code_total, exp_done, exp_total, all_passed


def parse_args(argv: list[str]) -> list[int]:
    if not argv or argv == ["all"]:
        return sorted(DAY_CHECKERS.keys())
    days: list[int] = []
    for arg in argv:
        if arg in ("-h", "--help"):
            print(__doc__)
            sys.exit(0)
        if arg.lower() == "all":
            return sorted(DAY_CHECKERS.keys())
        cleaned = arg.lower().removeprefix("day").lstrip("_0") or "0"
        if not cleaned.isdigit() or int(cleaned) not in DAY_CHECKERS:
            supported = ", ".join(str(d) for d in sorted(DAY_CHECKERS))
            print(f"参数无效: {arg!r}。当前支持的天数：{supported}，或使用 `all`。")
            sys.exit(2)
        day_num = int(cleaned)
        if day_num not in days:
            days.append(day_num)
    return days


def main(argv: list[str]) -> int:
    days = parse_args(argv)
    summary_rows: list[tuple[int, str, int, int, int, int, bool]] = []
    for day in days:
        cp, ct, ed, et, ok = run_day(day)
        summary_rows.append((day, DAY_CHECKERS[day][0], cp, ct, ed, et, ok))

    if len(summary_rows) > 1:
        print(f"\n{'=' * 64}")
        print("总览（Day 01 - Day 06）")
        print(f"{'=' * 64}")
        passed_days = 0
        for day, title, cp, ct, ed, et, ok in summary_rows:
            if ok:
                passed_days += 1
            badge = "✅ 已通过" if ok else "⬜ 待完成"
            print(f"  Day {day:02d} | 代码 {cp}/{ct} | 输出 {ed}/{et} | {badge} | {title}")
        print(f"\n整体通关天数：{passed_days} / {len(summary_rows)}")

    return 0 if all(row[-1] for row in summary_rows) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
