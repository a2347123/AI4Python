"""第 7 章：继承、方法重写、多重继承与多态。

运行：py examples/ch07_oop/03_inheritance_polymorphism.py
"""


# ---------- 1. 继承与方法重写 ----------
class Animal:
    def __init__(self, name: str) -> None:
        self.name = name

    def speak(self) -> str:
        return "……"

    def introduce(self) -> str:
        return f"我是{self.name}，叫声是：{self.speak()}"


class Dog(Animal):
    def __init__(self, name: str, breed: str) -> None:
        super().__init__(name)  # 调用父类的 __init__，复用父类的初始化逻辑
        self.breed = breed

    def speak(self) -> str:  # 方法重写：子类重新实现父类的方法
        return "汪汪汪"


class Cat(Animal):
    def speak(self) -> str:
        return "喵喵喵"


# ---------- 2. 多重继承 ----------
class Father:
    def hobby(self) -> str:
        return "下棋"

    def greet(self) -> str:
        return "你好，我是父亲"


class Mother:
    def cooking(self) -> str:
        return "做红烧肉"

    def greet(self) -> str:
        return "你好，我是母亲"


class Child(Father, Mother):
    pass  # 继承了两个父类的所有方法


# ---------- 3. 标准多态：同一个函数，传入不同对象得到不同行为 ----------
def make_sound(animal: Animal) -> str:
    return f"{animal.name}：{animal.speak()}"


# ---------- 4. 鸭子多态：不关心对象是什么类型，只要它有 speak 方法就行 ----------
class Duck:
    def speak(self) -> str:
        return "嘎嘎嘎"


class Robot:
    def __init__(self, model: str) -> None:
        self.model = model

    def speak(self) -> str:
        return "滴——你好"


def duck_typing(obj: object) -> str:
    """只要 obj 能调用 speak()，就能正常工作（这就是"鸭子类型"）。"""
    return obj.speak()  # type: ignore[attr-defined]


def main() -> None:
    dog = Dog("旺财", "中华田园犬")
    cat = Cat("咪咪")
    print(dog.introduce())
    print(cat.introduce())
    print(dog.breed, isinstance(dog, Dog), isinstance(dog, Animal))
    print(issubclass(Dog, Animal), issubclass(Animal, Dog))

    # 标准多态
    for animal in (dog, cat, Animal("无名")):
        print(make_sound(animal))

    # 多重继承与方法查找顺序（MRO）
    child = Child()
    print(child.hobby(), child.cooking())
    print(child.greet())  # Father 在 Mother 前面，先找到 Father.greet
    print([cls.__name__ for cls in Child.__mro__])  # ['Child', 'Father', 'Mother', 'object']

    # 鸭子多态：Duck 和 Robot 都没有继承 Animal，但都有 speak 方法
    for obj in (Duck(), Robot("R2-D2")):
        print(duck_typing(obj))


if __name__ == "__main__":
    main()
