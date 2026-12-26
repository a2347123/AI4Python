"""第 11 章：生成器（generator）—— 用 yield 写出更简单的迭代器。

生成器函数：函数体里出现 yield 的函数。调用它不会立刻执行函数体，而是返回一个生成器对象；
每次 next() 才执行到下一个 yield 处并「暂停」，下次从暂停的地方继续。
运行：py examples/ch11_iterators_generators/02_generators.py
"""

import sys
from collections.abc import Iterator


def countdown(n: int) -> Iterator[int]:
    """生成器函数：倒数 n, n-1, ..., 1。"""
    print("  [countdown] 开始执行")
    while n > 0:
        yield n  # 产出一个值，并暂停在这里
        n -= 1
    print("  [countdown] 执行结束")


def fibonacci(n: int) -> Iterator[int]:
    """生成前 n 个斐波那契数：1, 1, 2, 3, 5, ..."""
    a, b = 1, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def infinite_counter(start: int = 0) -> Iterator[int]:
    """无限生成器：没有结束，只能按需取用（不要直接 list() 它）。"""
    while True:
        yield start
        start += 1


def main() -> None:
    # ---------- 1. 生成器函数 vs 生成器对象 ----------
    gen = countdown(3)  # 此时函数体还没有执行！
    print(type(gen))    # <class 'generator'>
    print("刚创建时不会执行函数体")
    print(next(gen))    # 3：执行到第一个 yield 暂停
    print(next(gen))    # 2：从暂停处继续
    print(next(gen))    # 1
    try:
        next(gen)       # 再取一次：函数执行结束，抛出 StopIteration
    except StopIteration:
        print("取完了：抛出 StopIteration")

    # ---------- 2. 生成器也是迭代器 ----------
    gen = countdown(2)
    print(isinstance(gen, Iterator))  # True
    print(iter(gen) is gen)            # True：__iter__ 返回自身
    print(list(gen))                   # [2, 1]
    print(list(gen))                   # []：一次性，耗尽了

    # ---------- 3. 用 for 循环遍历生成器（最常用的方式） ----------
    print("前 8 个斐波那契数：", list(fibonacci(8)))
    for n in fibonacci(5):
        print(n, end=" ")
    print()

    # ---------- 4. 无限生成器：用多少取多少 ----------
    counter = infinite_counter(1)
    print([next(counter) for _ in range(5)])  # [1, 2, 3, 4, 5]

    # ---------- 5. 生成器的应用：按需处理数据，节省内存 ----------
    def take(n: int, iterable: Iterator[int]) -> Iterator[int]:
        """只取可迭代对象的前 n 个元素。"""
        for i, item in enumerate(iterable):
            if i >= n:
                break
            yield item

    # ---------- 6. 生成器表达式：和列表推导式写法很像，但小括号 --------------
    nums = range(1_000_000)
    list_result = [x * x for x in nums]     # 立刻算出 100 万个结果，占大量内存
    gen_result = (x * x for x in nums)      # 只是创建一个生成器，几乎不占内存
    print("列表大小（字节）：", sys.getsizeof(list_result))
    print("生成器大小（字节）：", sys.getsizeof(gen_result))
    print("生成器的前 5 个结果：", [next(gen_result) for _ in range(5)])
    print("再往后取 3 个：", [next(gen_result) for _ in range(3)])
    print("前 5 个偶数平方：", list(take(5, (x * x for x in infinite_counter(1) if x % 2 == 0))))


if __name__ == "__main__":
    main()
