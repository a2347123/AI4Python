"""第 5 章：函数的参数（位置、关键字、默认值、可变参数、参数解包）。

运行：py examples/ch05_functions/02_parameters.py
"""


# ---------- 1. 位置参数与关键字参数 ----------
def greet(name: str, gender: str, age: int, height: int) -> str:
    return f"我叫{name}，性别{gender}，年龄是{age}，身高是{height}cm"


# ---------- 2. 限制传参方式：/ 之前的参数只能按位置传，* 之后的参数只能按关键字传 ----------
def greet_strict(name: str, /, gender: str, *, age: int, height: int) -> str:
    return f"我叫{name}，性别{gender}，年龄是{age}，身高是{height}cm"


# ---------- 3. 参数默认值：有默认值的参数要放在没有默认值的参数后面 ----------
def greet_with_default(
    name: str, gender: str, age: int, height: int, msg: str = "你好"
) -> str:
    return f"我叫{name}，性别{gender}，年龄是{age}，身高是{height}cm，我想说：{msg}"


# ---------- 4. 可变位置参数 *args：接收任意多个位置参数，打包成元组 ----------
def sum_all(*args: int) -> int:
    print("  args 的类型：", type(args), "，内容：", args)
    return sum(args)


# ---------- 5. 可变关键字参数 **kwargs：接收任意多个关键字参数，打包成字典 ----------
def show_profile(**kwargs: object) -> dict[str, object]:
    print("  kwargs 的类型：", type(kwargs), "，内容：", kwargs)
    return kwargs


# ---------- 6. 混合使用：顺序必须是 位置参数 -> *args -> 默认参数 -> **kwargs ----------
def mixed(a: str, b: str, *args: str, c: str = "尚硅谷", **kwargs: object) -> None:
    print(f"  a={a}, b={b}, c={c}, args={args}, kwargs={kwargs}")


def main() -> None:
    # 位置参数：实参与形参的位置必须一一对应
    print(greet("张三", "男", 18, 172))
    # 关键字参数：按「形参名=值」传参，顺序可以任意
    print(greet(height=172, age=18, gender="男", name="张三"))
    # 混用：位置参数在前，关键字参数在后
    print(greet("张三", "男", height=172, age=18))

    # 限制传参方式
    print(greet_strict("张三", "男", age=18, height=172))
    print(greet_strict("张三", gender="男", age=18, height=172))
    # 错误写法（去掉注释会报 TypeError）：
    # greet_strict(name="张三", gender="男", age=18, height=172)  # name 必须按位置传
    # greet_strict("张三", "男", 18, height=172)                  # age 必须按关键字传

    # 默认值：不传就用默认值，传了就用传入的值
    print(greet_with_default("张三", "男", 18, 172))
    print(greet_with_default("张三", "男", 18, 172, "hello"))
    print(greet_with_default("张三", "男", 18, 172, msg="hello"))

    # 可变位置参数
    print("总和：", sum_all(1, 2, 3, 4))
    print("总和：", sum_all())

    # 可变关键字参数
    show_profile(name="张三", gender="男", age=18, height=172)

    # 混合使用
    mixed("张三", "男", "抽烟", "喝酒", age=18, height=172)

    # ---------- 7. 参数解包：把容器拆成一个个参数传进去 ----------
    nums = (10, 20, 30)
    print("解包元组：", sum_all(*nums))  # 等价于 sum_all(10, 20, 30)
    person = {"name": "李四", "gender": "女", "age": 20}
    show_profile(**person)  # 等价于 show_profile(name="李四", gender="女", age=20)


if __name__ == "__main__":
    main()
