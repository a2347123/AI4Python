"""第 5 章：函数的嵌套调用与递归调用。

运行：py examples/ch05_functions/04_recursion.py
"""


# ---------- 1. 嵌套调用：一个函数内部调用另一个函数 ----------
def test1() -> None:
    print("进入 test1")
    test2()
    print("退出 test1")


def test2() -> None:
    print("进入 test2")
    test3()
    print("退出 test2")


def test3() -> None:
    print("*** 正在执行 test3")


# ---------- 2. 递归调用：函数内部调用自己 ----------
def countdown(n: int) -> None:
    """使用递归从 n 倒着打印到 1。"""
    print(n, end=" ")
    if n > 1:  # 递归出口：n == 1 时不再调用自己
        countdown(n - 1)


def show_ascending(n: int) -> None:
    """递归先调用、后打印：输出顺序变成从小到大。"""
    if n > 1:
        show_ascending(n - 1)
    print(n, end=" ")


def factorial(num: int) -> int:
    """递归求阶乘：n! = n * (n-1)!，且 0! = 1。"""
    if num == 0:
        return 1
    return num * factorial(num - 1)


def factorial_iterative(num: int) -> int:
    """循环版阶乘：与递归版结果相同，但没有递归调用开销。"""
    result = 1
    for i in range(2, num + 1):
        result *= i
    return result


def fibonacci(n: int) -> int:
    """递归求斐波那契数列第 n 项：1, 1, 2, 3, 5, 8, ..."""
    if n <= 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def main() -> None:
    # 嵌套调用：test1 -> test2 -> test3，再逐层返回
    test1()

    # 递归：从大到小
    countdown(5)
    print()
    # 递归：从小到大
    show_ascending(5)
    print()

    print("6 的阶乘：", factorial(6))            # 720
    print("6 的阶乘（循环）：", factorial_iterative(6))
    print("斐波那契前 8 项：", [fibonacci(i) for i in range(1, 9)])

    # 注意：递归必须有「出口」，否则会无限调用自己，直到 RecursionError
    # 例如下面这种写法会报错：
    # def bad():
    #     bad()
    # bad()


if __name__ == "__main__":
    main()
