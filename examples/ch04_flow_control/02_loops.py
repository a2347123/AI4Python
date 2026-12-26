"""第 4 章：循环结构（while 循环、for 循环、嵌套循环）。

运行：py examples/ch04_flow_control/02_loops.py
"""


def main() -> None:
    # ---------- 1. while 循环：条件成立就重复执行 ----------
    n = 1
    while n <= 5:
        print(f"while 第 {n} 次：你好啊")
        n += 1  # 千万别忘记让条件有机会变假，否则会死循环
    print(f"循环结束后 n = {n}")

    # 小练习：1 + 2 + ... + 100
    total = 0
    i = 1
    while i <= 100:
        total += i
        i += 1
    print("1 到 100 的和：", total)

    # ---------- 2. for 循环：遍历可迭代对象中的每个元素 ----------
    for n in range(1, 6):          # range(1, 6) -> 1,2,3,4,5（含头不含尾）
        print(f"for 第 {n} 次：你好啊")

    for ch in "abcdef":            # 遍历字符串
        print(ch, end=" ")
    print()

    for day in range(3):           # range(3) -> 0,1,2
        print(f"day = {day}")

    for step in range(0, 10, 2):   # 步长为 2 -> 0,2,4,6,8
        print(step, end=" ")
    print()

    for x in [10, 20, 30]:         # 遍历列表
        print(x, end=" ")
    print()

    # ---------- 3. 嵌套循环 ----------
    # 每天做 3 组俯卧撑，坚持 3 天
    for day in range(1, 4):
        print(f"---- 第 {day} 天 ----")
        for group in range(1, 4):
            print(f"  第 {group} 组仰卧起坐")

    # 嵌套循环小案例：打印 4 行 5 列的星号矩形
    for _ in range(4):
        for _ in range(5):
            print("*", end="")
        print()  # 每行结束换行


if __name__ == "__main__":
    main()
