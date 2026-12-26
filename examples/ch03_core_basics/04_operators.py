"""第 3 章：运算符（算术、赋值、比较、逻辑、成员、身份）。

运行：py examples/ch03_core_basics/04_operators.py
"""


def main() -> None:
    # ---------- 1. 算术运算符 ----------
    print(9 + 7)    # 加：16
    print(7 - 2)    # 减：5
    print(3 * 4)    # 乘：12
    print(9 / 3)    # 除：3.0（结果永远是 float）
    print(9 // 6)   # 整除（向下取整）：1
    print(9 % 6)    # 取余：3
    print(2**3)     # 幂：8
    print("abc" * 2)  # 字符串重复：abcabc

    # ---------- 2. 赋值运算符 ----------
    age = 18
    age += 1     # 等价于 age = age + 1
    print(age)   # 19
    price = 100
    price *= 0.8  # 等价于 price = price * 0.8
    print(price)  # 80.0
    seconds = 386
    seconds %= 60
    print(seconds)  # 26
    a, b = 2, 3
    a **= b
    print(a)      # 8

    # ---------- 3. 比较运算符 ----------
    a, b, c = 5, 7, "5"
    print(a == c)   # False：5 和 '5' 类型不同
    print(a != b)   # True
    print(a < b)    # True
    print(a >= 6)   # False
    # 字符串也可以比较：按字符的 Unicode 编码逐个比较
    print("abc" == "abc666")  # False
    print("abc" < "abd")      # True
    print(ord("a"), chr(97))  # 97 'a'：字符与编码互相转换

    # ---------- 4. 逻辑运算符 ----------
    # and：都为真才为真；or：有一个为真就为真；not：取反
    print(True and False, True or False, not True)
    # 短路求值：and 左边为假时，右边不会执行；or 左边为真时，右边不会执行
    print(False and 3 / 0)  # False
    print(True or 3 / 0)    # True
    # and / or 返回的是参与运算的值本身，而不一定是 True / False
    print(2 - 2 and True)    # 0
    print("" and True)       # 空字符串
    print("你好" or "尚硅谷")  # 你好
    print(False or 8 / 2)    # 4.0
    print(not 0, not "abc")  # True False

    # ---------- 5. 成员运算符与身份运算符 ----------
    print("a" in "apple")        # True
    print("banana" not in "apple")  # True
    print(2 in [1, 2, 3])        # True
    x = [1, 2, 3]
    y = [1, 2, 3]
    print(x == y)   # True：内容相等
    print(x is y)   # False：不是同一个对象
    print(x is not y)  # True

    # ---------- 6. 运算符优先级（常用规则） ----------
    # 括号 > 幂 > 乘除整除取余 > 加减 > 比较 > not > and > or
    print(2 + 3 * 4)        # 14
    print((2 + 3) * 4)      # 20
    print(not 3 > 2 or 1 > 2)  # False
    print(1 + 1 == 2 and 2 + 2 == 4)  # True


if __name__ == "__main__":
    main()
