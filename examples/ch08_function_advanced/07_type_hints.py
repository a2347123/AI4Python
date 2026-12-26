"""第 8 章：类型注解（变量类型注解、函数类型注解）。

说明：类型注解只是「提示」，Python 运行时不会强制检查；配合 IDE、mypy/pyright
等工具可以在写代码时提前发现类型问题。
运行：py examples/ch08_function_advanced/07_type_hints.py
"""

from collections.abc import Callable

# ---------- 1. 变量类型注解 ----------
age: int = 18
weight: float = 65.2
name: str = "张三"
is_student: bool = True
scores: list[int] = [88, 95, 72]
person: dict[str, str] = {"name": "张三", "city": "北京"}
point: tuple[int, int] = (3, 4)
tags: set[str] = {"python", "基础"}

# 可以是 None 的类型用「| None」表示
nickname: str | None = None

# 类型别名：给复杂类型起个名字
Score = float
Matrix = list[list[int]]

data: Matrix = [[1, 2], [3, 4]]


# ---------- 2. 函数类型注解：参数后加「: 类型」，括号后加「-> 返回类型」 ----------
def add(a: int, b: int) -> int:
    return a + b


def greet(name: str, times: int = 1) -> str:
    return f"你好，{name}！" * times


def find_score(name: str, score_map: dict[str, float]) -> float | None:
    """找到返回分数，找不到返回 None。"""
    return score_map.get(name)


def apply(func: Callable[[int], int], value: int) -> int:
    """接收一个「int -> int」的函数作为参数。"""
    return func(value)


def split_name(full_name: str) -> tuple[str, str]:
    """返回多个值时，注解写成元组类型。"""
    first, last = full_name.split("-", 1)
    return first, last


def main() -> None:
    print(age, weight, name, is_student)
    print(scores, person, point, tags, nickname, data)

    print(add(1, 2))
    print(greet("张三", 2))
    print(find_score("张三", {"张三": 95.5}), find_score("李四", {"张三": 95.5}))

    # 函数本身也是对象，可以传入带注解的函数
    print(apply(lambda x: x * x, 7))

    first, last = split_name("张-三")
    print(first, last)

    # 查看函数注解
    print(add.__annotations__)
    print(greet.__annotations__)

    # 类型注解不会被强制检查：下面这行运行时不报错，但静态检查工具会提示
    print(add("1", "2"))  # type: ignore[arg-type]


if __name__ == "__main__":
    main()
