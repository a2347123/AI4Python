"""第 7 章：面向对象 —— 类的定义、创建实例、实例属性与实例方法。

面向对象：把「数据（属性）」和「操作数据的函数（方法）」封装到类里，再用类创建对象。
运行：py examples/ch07_oop/01_class_basics.py
"""


class Person:
    """人类（类名使用大驼峰命名法）。"""

    def __init__(self, name: str, age: int) -> None:
        # __init__ 在创建实例时自动调用，用来给实例初始化属性
        # self 表示「当前正在创建/使用的那个实例」
        self.name = name   # 实例属性：每个实例各有一份
        self.age = age

    def speak(self, msg: str) -> str:
        """实例方法：第一个参数必须是 self。"""
        return f"{self.name}（{self.age}岁）说：{msg}"


def main() -> None:
    # ---------- 1. 创建实例（实例化） ----------
    p1 = Person("张三", 18)
    p2 = Person("李四", 22)

    # ---------- 2. 通过「实例.属性名」访问、修改属性 ----------
    print(p1.name, p1.age)
    print(p2.name, p2.age)
    p1.age = 19  # 修改属性
    print(p1.name, p1.age)
    print(p1.__dict__)  # {'name': '张三', 'age': 19}：查看实例身上的所有属性

    # 也可以事后追加新属性（不推荐，属性最好在 __init__ 里统一定义）
    p1.city = "北京"
    print(p1.__dict__)

    # ---------- 3. 通过「实例.方法名()」调用方法 ----------
    print(p1.speak("好好学习"))
    print(p2.speak("天天向上"))

    # ---------- 4. 查看实例由哪个类创建、是否是某个类的实例 ----------
    print(type(p1).__name__)      # Person
    print(isinstance(p1, Person))  # True
    print(p1)                      # 默认打印：<__main__.Person object at 0x...>
    print(Person("王五", 25).speak("你好"))


if __name__ == "__main__":
    main()
