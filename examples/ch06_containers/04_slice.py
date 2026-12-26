"""第 6 章：序列的切片操作（列表、元组、字符串都支持切片）。

语法：序列[起始下标:结束下标:步长]
    - 含头不含尾：包含起始下标，不包含结束下标
    - 起始/结束下标可以省略，下标的负数表示从后往前数
    - 步长默认是 1；步长为负数时从右往左取

运行：py examples/ch06_containers/04_slice.py
"""


def reverse_text(text: str) -> str:
    """使用切片反转字符串。"""
    return text[::-1]


def is_palindrome(text: str) -> bool:
    """判断回文：正着读和反着读一样。"""
    return text == text[::-1]


def main() -> None:
    nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(nums[2:5])      # [2, 3, 4]
    print(nums[:3])       # [0, 1, 2]：从头开始取
    print(nums[7:])       # [7, 8, 9]：取到末尾
    print(nums[:])        # 复制整个列表
    print(nums[-3:])      # [7, 8, 9]：最后 3 个
    print(nums[-3:-1])    # [7, 8]
    print(nums[1:8:2])    # [1, 3, 5, 7]：步长为 2
    print(nums[::3])      # [0, 3, 6, 9]
    print(nums[::-1])     # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]：反转
    print(nums[8:2:-2])   # [8, 6, 4]：步长为负，从右往左取
    print(nums[100:])     # []：切片越界不会报错

    # 字符串和元组同样支持切片
    text = "abcdefg"
    print(text[1:4], text[::-1], text[-2:], type(text[1:4]))
    t = (10, 20, 30, 40)
    print(t[1:3], t[::-1])

    # 切片赋值（只对列表有效）：可以改变列表长度
    scores = [88, 95, 56, 72, 60]
    scores[1:3] = [100, 99, 98]
    print("切片赋值后：", scores)
    del scores[1:3]  # 删除切片
    print("删除切片后：", scores)

    # 小练习：反转字符串、判断回文
    print(reverse_text("Python"), is_palindrome("level"), is_palindrome("hello"))


if __name__ == "__main__":
    main()
