"""第 3 章：输入语句 input()（交互式示例，运行后请按提示输入）。

运行：py examples/ch03_core_basics/06_input_demo.py
"""


def main() -> None:
    # input() 会暂停程序，等待用户输入一行内容并回车
    # 注意：input() 返回的永远是字符串（str），需要数字时要手动转换
    name = input("请输入你的姓名：")
    age_text = input("请输入你的年龄：")
    age = int(age_text)
    print(f"你好，{name}！明年你 {age + 1} 岁。")

    weight = float(input("请输入你的体重（kg）："))
    print(f"你的体重是 {weight} kg，约等于 {weight:.1f} 公斤")

    # 小练习：输入两个整数，输出它们的和
    a = int(input("请输入第一个整数："))
    b = int(input("请输入第二个整数："))
    print(f"{a} + {b} = {a + b}")


if __name__ == "__main__":
    main()
