"""第 8 章：重新认识函数 —— 函数也是对象（可赋值、可传参、可返回、有属性）。

运行：py examples/ch08_function_advanced/01_functions_as_objects.py
"""

from collections.abc import Callable


# ---------- 1. 函数是 function 类型的对象 ----------
def welcome(name: str) -> str:
    return f"欢迎你，{name}！"


# ---------- 2. 多返回值：本质上返回的是一个元组 ----------
def min_max(nums: list[int]) -> tuple[int, int]:
    return min(nums), max(nums)


# ---------- 3. 高阶函数：参数或返回值是「函数」的函数 ----------
def caller(func: Callable[[str], str], value: str) -> str:
    """参数是函数。"""
    return func(value)


def outer(prefix: str) -> Callable[[str], str]:
    """返回值是函数。"""
    def inner(text: str) -> str:
        return f"{prefix}：{text}"

    return inner


def main() -> None:
    # 函数是对象：可以动态添加属性、赋值给变量、放进容器
    print(type(welcome))        # <class 'function'>
    welcome.author = "尚硅谷"    # type: ignore[attr-defined]
    print(welcome.__name__, welcome.author)
    hi = welcome                # 把函数对象赋值给变量（注意没有括号）
    print(hi("张三"))            # 通过变量调用
    funcs = [welcome, str.upper]
    for func in funcs:
        print(func("abc"))

    # 多返回值：解包接收
    result = min_max([3, 1, 4, 1, 5])
    print(result, type(result))  # (1, 5) <class 'tuple'>
    low, high = min_max([3, 1, 4, 1, 5])
    print(low, high)

    # 参数打包与解包
    def add(a: int, b: int, c: int) -> int:
        return a + b + c

    numbers = [1, 2, 3]
    print(add(*numbers))          # 列表解包成位置参数
    info = {"a": 1, "b": 2, "c": 3}
    print(add(**info))            # 字典解包成关键字参数

    # 高阶函数：把函数作为参数传入
    print(caller(welcome, "李四"))
    print(caller(str.upper, "hello"))
    print(caller(len, "hello"))

    # 高阶函数：函数作为返回值
    with_prefix = outer("提示")
    print(with_prefix("今天也要加油"))

    # 条件表达式（三元表达式）
    age = 20
    print("成年" if age >= 18 else "未成年")
    print("及格" if 75 >= 60 else "不及格")


if __name__ == "__main__":
    main()
