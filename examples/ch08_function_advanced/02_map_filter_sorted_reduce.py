"""第 8 章：匿名函数 lambda 与几个常用的数据处理函数。

运行：py examples/ch08_function_advanced/02_map_filter_sorted_reduce.py
"""

from functools import reduce


def main() -> None:
    # ---------- 1. lambda 匿名函数：只有一行的简单函数 ----------
    def add(a: int, b: int) -> int:
        return a + b

    add_lambda = lambda a, b: a + b  # noqa: E731  （教学演示：实际项目推荐用 def）
    print(add(2, 3), add_lambda(2, 3))

    # ---------- 2. map：把每个元素都按同样规则转换 ----------
    nums = [1, 2, 3, 4]
    doubled = map(lambda x: x * 2, nums)
    print(doubled)             # map 返回的是迭代器（一次性的，看完就没了）
    print(list(doubled))       # [2, 4, 6, 8]
    print(list(map(str, nums)))        # ['1', '2', '3', '4']

    # ---------- 3. filter：按条件筛选元素 ----------
    people = [
        {"name": "张三", "age": 18},
        {"name": "李四", "age": 15},
        {"name": "王五", "age": 25},
    ]
    adults = filter(lambda p: p["age"] >= 18, people)
    print(list(adults))
    # 不传函数时，自动过滤掉「假值」：0、''、None、False 等
    print(list(filter(None, [0, 1, "", "a", None, False, [1]])))

    # ---------- 4. sorted：排序（可指定排序依据 key） ----------
    words = ["banana", "apple", "cherry", "fig"]
    print(sorted(words))                         # 默认按字典序
    print(sorted(words, key=len))                # 按长度
    print(sorted(words, key=len, reverse=True))  # 按长度降序
    print(sorted(people, key=lambda p: p["age"]))  # 按字典字段排序
    print(sorted(people, key=lambda p: p["age"], reverse=True))

    # max / min 同样支持 key 参数
    print(max(people, key=lambda p: p["age"]))   # 年龄最大的人
    print(min(words, key=len))

    # ---------- 5. reduce：把列表「合并」成一个值 ----------
    print(reduce(lambda a, b: a + b, [1, 2, 3, 4]))         # 10：累加
    print(reduce(lambda a, b: a * b, [1, 2, 3, 4]))         # 24：累乘
    print(reduce(lambda a, b: a + b, ["a", "b", "c"], "!"))  # '!abc'：带初始值


if __name__ == "__main__":
    main()
