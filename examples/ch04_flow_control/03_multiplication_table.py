"""第 4 章：九九乘法表（嵌套循环的经典案例）。

运行：py examples/ch04_flow_control/03_multiplication_table.py
"""


def multiplication_table(n: int = 9) -> str:
    """生成 n x n 的乘法表文本（第 row 行有 row 个算式）。"""
    lines = []
    for row in range(1, n + 1):
        cells = []
        for col in range(1, row + 1):
            # <2 表示左对齐、最少占 2 个字符，让每一列对齐
            cells.append(f"{col}*{row}={col * row:<2}")
        lines.append(" ".join(cells))
    return "\n".join(lines)


def main() -> None:
    # print 的 end 参数默认为 '\n'（换行）；改成 '\t' 可以让内容不换行、以制表符分隔
    print("你好", end=" ")
    print("尚硅谷")

    print(multiplication_table())


if __name__ == "__main__":
    main()
