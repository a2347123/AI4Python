"""第 3 章：进制（二进制、八进制、十进制、十六进制）与相互转换。

运行：py examples/ch03_core_basics/05_number_systems.py
"""


def main() -> None:
    # ---------- 1. 代码中如何表示不同进制 ----------
    num_bin = 0b11001   # 0b 开头：二进制
    num_oct = 0o1034    # 0o 开头：八进制
    num_hex = 0x1CF     # 0x 开头：十六进制
    # Python 在计算和打印时会自动把它们当成十进制数处理
    print(num_bin, num_oct, num_hex)  # 25 540 463
    print(num_bin + 1)                # 26
    print(num_hex > 400)              # True

    # ---------- 2. 十进制 -> 其他进制（内置函数返回字符串） ----------
    n = 463
    print(bin(n))  # '0b111001111'
    print(oct(n))  # '0o717'
    print(hex(n))  # '0x1cf'

    # ---------- 3. 其他进制 -> 十进制：int(字符串, 进制) ----------
    print(int("11001", 2))    # 25
    print(int("1034", 8))     # 540
    print(int("1cf", 16))     # 463
    print(int("0b11001", 2))  # 带前缀也能识别

    # ---------- 4. 拓展：位运算（了解即可） ----------
    a, b = 0b1010, 0b1100
    print(a & b)    # 按位与：0b1000 = 8
    print(a | b)    # 按位或：0b1110 = 14
    print(a ^ b)    # 按位异或：0b0110 = 6
    print(a << 1)   # 左移 1 位：20（相当于乘 2）
    print(a >> 1)   # 右移 1 位：5（相当于整除 2）


if __name__ == "__main__":
    main()
