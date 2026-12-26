"""第 8 章：闭包（closure）—— 内层函数「记住」了外层函数的变量。

运行：py examples/ch08_function_advanced/05_closures.py
"""

from collections.abc import Callable


def make_counter(start: int = 0) -> Callable[[], int]:
    """返回一个计数器函数，每次调用结果加 1。

    count 是外层函数的局部变量，inner 引用了它；
    即使外层函数 make_counter 已经执行完毕，count 依然被 inner 保存着。
    """
    count = start

    def inner() -> int:
        nonlocal count  # 声明 count 来自外层作用域，而不是新建一个局部变量
        count += 1
        return count

    return inner


def make_adder(n: int) -> Callable[[int], int]:
    """返回一个「加上 n」的函数。"""
    def add(x: int) -> int:
        return x + n

    return add


def make_multiplier(factor: int) -> Callable[[int], int]:
    def multiply(x: int) -> int:
        return x * factor

    return multiply


def main() -> None:
    # ---------- 1. 闭包的基本形式 ----------
    counter1 = make_counter()
    counter2 = make_counter(10)
    print(counter1())  # 1
    print(counter1())  # 2
    print(counter1())  # 3
    print(counter2())  # 11：两个计数器各自保存自己的 count，互不干扰

    # ---------- 2. 多个闭包共享外层变量 ----------
    add5 = make_adder(5)
    add100 = make_adder(100)
    print(add5(1), add5(10), add100(1))  # 6 15 101

    # ---------- 3. 用闭包保存「配置」，生成一系列相似的函数 ----------
    double = make_multiplier(2)
    triple = make_multiplier(3)
    print(double(7), triple(7))  # 14 21

    # ---------- 4. 查看闭包保存的变量 ----------
    print(counter1.__closure__)              # 单元格对象组成的元组
    print([cell.cell_contents for cell in counter1.__closure__])  # [3]

    # ---------- 5. 注意点：循环中用 lambda 捕获变量 ----------
    funcs = [lambda x, i=i: x + i for i in range(3)]  # 用默认参数“固定”当时的 i
    print([f(10) for f in funcs])  # [10, 11, 12]
    # 如果写成 [lambda x: x + i for i in range(3)]，循环结束时 i=2，三个结果都会是 12

    # ---------- 6. 闭包的优缺点 ----------
    # 优点：保存状态又不用全局变量；可以做工厂函数、装饰器的基础
    # 缺点：外层变量一直留在内存里；调试时不如普通函数直观


if __name__ == "__main__":
    main()
