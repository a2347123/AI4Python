"""第 3 章：数据类型转换。

运行：py examples/ch03_core_basics/03_type_conversion.py
"""


def main() -> None:
    # ---------- 1. 为什么需要类型转换 ----------
    # input() 读到的内容永远是字符串，哪怕用户输入的是数字
    age_text = "18"
    print(age_text + "1")       # '181'：字符串拼接
    print(int(age_text) + 1)    # 19：先转成整数，再做加法

    # ---------- 2. 显式转换 ----------
    # 转整型 int()：字符串、浮点数、布尔值都能转（小数部分直接截断）
    print(int("18"), int(3.99), int(True), int(False))
    # 转浮点型 float()
    print(float("65.2"), float(18), float("1e2"))
    # 转字符串 str()
    print(str(18), str(65.2), str(True), str(None))
    # 转布尔 bool()：0、0.0、''、None、空容器等「空值」为 False，其余为 True
    print(bool(0), bool(1), bool(""), bool("0"), bool(None), bool([]))

    # ---------- 3. 隐式转换（自动发生） ----------
    print(1 + 2.5)       # 3.5：int 自动转为 float
    print(True + True)   # 2：bool 参与运算时当作 1/0
    print(1 == 1.0)      # True：比较时也会做数值上的转换

    # ---------- 4. 转换失败会抛出 ValueError ----------
    text = "abc"
    try:
        int(text)  # 'abc' 不是合法的整数格式
    except ValueError as exc:
        print(f"转换失败：{exc}")

    # ---------- 5. 小练习：字符串数值计算 ----------
    price = "19.9"
    count = "3"
    total = float(price) * int(count)
    print(f"单价 {price} 元 x {count} 件 = {total:.2f} 元")


if __name__ == "__main__":
    main()
