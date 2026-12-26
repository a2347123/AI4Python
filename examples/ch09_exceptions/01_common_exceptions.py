"""第 9 章：错误与异常 —— 认识常见的内置异常类型。

错误（Error）：语法写错了，代码根本无法运行，例如少写冒号、括号不匹配。
异常（Exception）：语法没问题，但运行过程中出了状况，例如除以 0、下标越界。
运行：py examples/ch09_exceptions/01_common_exceptions.py
"""


def show(label: str, func) -> None:
    """执行 func，捕获并打印它抛出的异常。"""
    try:
        func()
    except Exception as exc:  # 教学演示：统一捕获，方便观察异常类型
        print(f"{label:<14} -> {type(exc).__name__}: {exc}")


def zero_division() -> float:
    return 10 / 0


def type_error() -> str:
    return "abc" + 1  # type: ignore[operator]


def attribute_error() -> None:
    "abc".append("d")  # type: ignore[attr-defined]


def index_error() -> int:
    return [1, 2, 3][10]


def name_error() -> None:
    return undefined_variable  # noqa: F821  # 使用了不存在的变量名


def key_error() -> int:
    return {"name": "张三"}["age"]


def value_error() -> int:
    return int("abc")


def main() -> None:
    show("ZeroDivisionError", zero_division)   # 除数为 0
    show("TypeError", type_error)              # 数据类型不匹配
    show("AttributeError", attribute_error)    # 对象没有这个属性/方法
    show("IndexError", index_error)            # 下标越界
    show("NameError", name_error)              # 使用了不存在的变量
    show("KeyError", key_error)                # 字典里没有这个 key
    show("ValueError", value_error)            # 类型对，但值不合法

    # 没有用 try 捕获的异常，会让程序终止并打印 Traceback：
    # print(10 / 0)  # ZeroDivisionError: division by zero


if __name__ == "__main__":
    main()
