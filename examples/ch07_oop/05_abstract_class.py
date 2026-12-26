"""第 7 章：抽象类（abc 模块）。

抽象类用于「规定子类必须实现哪些方法」，本身不能被实例化。
运行：py examples/ch07_oop/05_abstract_class.py
"""

import math
from abc import ABC, abstractmethod


class Shape(ABC):
    """抽象基类：图形。子类必须实现 area() 和 perimeter()。"""

    @abstractmethod
    def area(self) -> float:
        """计算面积（没有具体实现，由子类完成）。"""

    @abstractmethod
    def perimeter(self) -> float:
        """计算周长。"""

    # 抽象类里也可以有普通方法（已经实现好的通用逻辑）
    def describe(self) -> str:
        return f"{type(self).__name__}：面积={self.area():.2f}，周长={self.perimeter():.2f}"


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius**2

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


class BadShape(Shape):
    """只实现了 area，没有实现 perimeter —— 依然无法实例化。"""

    def area(self) -> float:
        return 0.0


def main() -> None:
    circle = Circle(3)
    rect = Rectangle(4, 5)
    print(circle.describe())
    print(rect.describe())

    # 抽象类不能直接实例化
    try:
        Shape()  # type: ignore[abstract]
    except TypeError as exc:
        print("抽象类不能实例化：", exc)

    # 子类没有实现全部抽象方法，也不能实例化
    try:
        BadShape()  # type: ignore[abstract]
    except TypeError as exc:
        print("未实现全部抽象方法：", exc)


if __name__ == "__main__":
    main()
