"""第 11 章：迭代器（iterator）。

概念：
    可迭代对象（iterable）：能用 for 循环遍历的对象，实现了 __iter__ 方法，
        如 list、str、dict、range。
    迭代器（iterator）：既能用 for、也能用 next() 逐个取值的对象，
        同时实现了 __iter__ 和 __next__。
    iter(可迭代对象) 会得到一个迭代器；next(迭代器) 取出下一个值，取完时抛出 StopIteration。

运行：py examples/ch11_iterators_generators/01_iterators.py
"""

from collections.abc import Iterable, Iterator


class CountdownIterator:
    """倒数迭代器：实现 __iter__ 和 __next__。"""

    def __init__(self, current: int) -> None:
        self.current = current

    def __iter__(self) -> "CountdownIterator":
        # 迭代器本身也是可迭代对象，__iter__ 返回自身
        return self

    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration  # 迭代结束的信号
        value = self.current
        self.current -= 1
        return value


class Countdown:
    """可迭代对象：实现 __iter__，每次遍历都返回一个「全新」的迭代器。"""

    def __init__(self, start: int) -> None:
        self.start = start

    def __iter__(self) -> CountdownIterator:
        return CountdownIterator(self.start)


def main() -> None:
    # ---------- 1. 可迭代对象 vs 迭代器 ----------
    nums = [1, 2, 3]
    # 列表可迭代，但不是迭代器
    print(isinstance(nums, Iterable), isinstance(nums, Iterator))  # True False
    print(isinstance("abc", Iterable), isinstance("abc", Iterator))  # True False
    print(isinstance(range(3), Iterable), isinstance(range(3), Iterator))  # True False

    # ---------- 2. iter() 获取迭代器，next() 逐个取值 ----------
    it = iter(nums)
    print(isinstance(it, Iterator))     # True
    print(next(it), next(it), next(it))  # 1 2 3
    try:
        next(it)
    except StopIteration:
        print("取完了：抛出 StopIteration")

    # ---------- 3. for 循环背后的逻辑 ----------
    # for 会先调用 iter() 得到迭代器，再不断调用 next()，直到捕获 StopIteration
    it = iter("abc")
    while True:
        try:
            ch = next(it)
        except StopIteration:
            break
        print(ch, end=" ")
    print()

    # ---------- 4. 迭代器只能走一遍 ----------
    it = iter([10, 20, 30])
    print(list(it))  # [10, 20, 30]：第一次遍历把迭代器耗尽了
    print(list(it))  # []：第二次就没有元素了
    print(list([10, 20, 30]))  # 每次都从列表重新生成迭代器，所以可以反复遍历

    # ---------- 5. 自定义可迭代对象与迭代器 ----------
    countdown = Countdown(3)
    print(list(countdown))      # [3, 2, 1]
    print(list(countdown))      # 每次都会得到新的迭代器，所以还能再遍历一次
    for n in countdown:
        print(n, end=" ")
    print()

    # ---------- 6. 一些常见的内置迭代器 ----------
    print(list(enumerate("ab")))   # [(0, 'a'), (1, 'b')]
    print(list(zip([1, 2], "ab")))  # [(1, 'a'), (2, 'b')]
    print(list(map(str, [1, 2])))   # ['1', '2']
    print(list(filter(None, [0, 1, 2])))  # [1, 2]
    print(isinstance(enumerate("ab"), Iterator), isinstance(zip([1], "a"), Iterator))  # True True


if __name__ == "__main__":
    main()
