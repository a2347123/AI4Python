"""第 6 章：元组（tuple）—— 定义、读取、不可修改、常用方法、解包。

运行：py examples/ch06_containers/02_tuple.py
"""


def sum_all(*args: int) -> int:
    """函数的可变参数 *args 收到的就是一个元组。"""
    print("  *args 的类型：", type(args), "内容：", args)
    return sum(args)


def main() -> None:
    # ---------- 1. 定义元组 ----------
    scores = (88, 95, 56, 72)
    names = "张三", "李四", "王五"   # 不加圆括号也可以（靠逗号区分）
    mixed = ("张三", 18, 65.2)
    empty = ()                        # 空元组
    single = (18,)                    # 只有一个元素时，逗号不能省！
    not_tuple = (18)                  # 没有逗号，这就是普通的整数 18
    print(scores, names, mixed, empty, single, type(single), not_tuple)

    # ---------- 2. 读取数据：和列表一样支持下标 ----------
    print(names[0], names[-1], names[0:2])  # 张三 王五 ('张三', '李四')
    print(len(names), names.index("李四"), names.count("王五"))

    # ---------- 3. 元组不可修改 ----------
    # names[0] = "赵六"  # TypeError: 'tuple' object does not support item assignment
    # 但元组里如果放着可变对象（如列表），可变对象内部的内容仍然可以修改
    info = ("张三", ["北京", "上海"])
    info[1].append("广州")
    print("元组内的列表被修改了：", info)

    # ---------- 4. 常用内置函数 ----------
    scores = (88, 95, 56, 72)
    print(max(scores), min(scores), sum(scores), len(scores))  # 95 56 311 4
    print(sorted(scores))   # [56, 72, 88, 95]：返回的是新的列表

    # ---------- 5. 遍历 ----------
    for name in names:
        print(name, end=" ")
    print()
    for i, name in enumerate(names):
        print(f"{i}:{name}", end=" ")
    print()

    # ---------- 6. 解包：把元组里的元素依次赋给多个变量 ----------
    a, b, c = names
    print(a, b, c)
    first, *rest = names     # 带星号可以接收剩余的元素（得到列表）
    print(first, rest)
    *rest, last = names
    print(rest, last)

    # 解包传参
    def add(x: int, y: int) -> int:
        return x + y

    pair = (3, 4)
    print("解包传参：", add(*pair))

    # ---------- 7. *args 就是元组 ----------
    sum_all(1, 2, 3)

    # ---------- 8. 元组 vs 列表 ----------
    # 元组：有序、可重复、不可修改；占用内存更小；适合存放"固定不变"的一组数据
    # 列表：有序、可重复、可修改；适合存放"会变化"的一组数据


if __name__ == "__main__":
    main()
