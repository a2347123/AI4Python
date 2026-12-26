"""第 5 章：函数的基本使用（定义、调用、参数、返回值、说明文档）。

运行：py examples/ch05_functions/01_function_basics.py
"""


# ---------- 1. 定义函数与调用函数 ----------
def welcome() -> None:
    """打印欢迎语：没有参数，也没有返回值。"""
    print("欢迎来到尚硅谷课堂！")
    print("尚硅谷，让天下没有难学的技术！")


# ---------- 2. 参数：让函数处理不同的数据 ----------
def order(num: int, dish: str) -> None:
    """点菜：num 是份数，dish 是菜名（形参）。"""
    print(f"您点的是：{num} 份 {dish}")
    print(f"{dish} 可是很好吃的！你只点了 {num} 份，够吃吗？\n")


# ---------- 3. 返回值：把计算结果交回给调用方 ----------
def add(n1: int, n2: int) -> int:
    """计算两个数相加的结果。

    Args:
        n1: 第一个数
        n2: 第二个数

    Returns:
        两个数的和
    """
    return n1 + n2


def add_without_return(n1: int, n2: int) -> None:
    """只打印不返回：调用结果是 None。"""
    print(f"{n1} + {n2} = {n1 + n2}")


def main() -> None:
    # 调用函数：函数名 + 括号。函数可以重复调用
    welcome()
    welcome()

    # 调用时传入的值叫「实参」，按位置一一对应形参
    order(1, "辣椒炒肉")
    order(2, "辣子鸡")

    # 接收返回值
    result = add(100, 200)
    print("add(100, 200) =", result)

    # 没有 return 的函数，返回值默认是 None；print() 本身也没有返回值
    value = add_without_return(1, 2)
    print("没有返回值的函数返回：", value)
    print("print() 的返回值：", print("hello"))

    # 查看函数的说明文档
    print(add.__doc__)
    print(help(add))


if __name__ == "__main__":
    main()
