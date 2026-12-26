"""第 7 章：实例属性 vs 类属性；实例方法、类方法、静态方法。

运行：py examples/ch07_oop/02_attributes_methods.py
"""

from datetime import date


class Person:
    # 类属性：定义在类里、方法外，所有实例共享同一份
    planet = "地球"
    max_age = 150

    def __init__(self, name: str, age: int, gender: str) -> None:
        if not 0 <= age <= Person.max_age:
            raise ValueError(f"年龄必须在 0~{Person.max_age} 之间")
        # 实例属性：每个实例各自一份
        self.name = name
        self.age = age
        self.gender = gender

    # ---------- 实例方法：第一个参数是 self，必须通过实例调用 ----------
    def introduce(self) -> str:
        return f"我叫{self.name}，今年{self.age}岁，来自{self.planet}"

    # ---------- 类方法：第一个参数是 cls（代表类本身），通过类调用 ----------
    @classmethod
    def change_planet(cls, new_planet: str) -> None:
        """修改类属性，所有实例都会受影响。"""
        cls.planet = new_planet

    @classmethod
    def from_text(cls, text: str) -> "Person":
        """替代构造方法：根据 '李华-2003-女' 这样的文本创建实例。"""
        name, birth_year, gender = text.split("-")
        age = date.today().year - int(birth_year)
        return cls(name, age, gender)

    # ---------- 静态方法：既不用 self 也不用 cls，本质是放在类里的普通函数 ----------
    @staticmethod
    def is_adult(birth_year: int) -> bool:
        return date.today().year - birth_year >= 18

    @staticmethod
    def mask_idcard(idcard: str) -> str:
        """身份证号脱敏：保留前 6 位和后 4 位。"""
        return idcard[:6] + "*" * 8 + idcard[-4:]


def main() -> None:
    p1 = Person("张三", 18, "男")
    p2 = Person("李四", 22, "女")
    print(p1.introduce())
    print(p2.introduce())

    # 类属性可以通过类访问，也可以通过实例访问（但推荐用类访问）
    print(Person.planet, p1.planet)

    # 通过「实例.属性名 = 值」赋值时，只会在该实例上新建/修改同名属性，不会影响类属性
    p1.planet = "火星"
    print("p1.planet =", p1.planet, "；Person.planet =", Person.planet, "；p2.planet =", p2.planet)
    print(p1.__dict__)  # 实例自身的属性里多了 planet

    # 类方法：通过类调用
    Person.change_planet("月球")
    print("类属性修改后：", Person.planet, p1.planet, p2.planet)

    # 类方法当替代构造方法使用
    p3 = Person.from_text(f"李华-{date.today().year - 23}-女")
    print(p3.introduce())

    # 静态方法：通过类调用
    print(Person.is_adult(date.today().year - 20), Person.is_adult(date.today().year - 15))
    print(Person.mask_idcard("110101199001011234"))


if __name__ == "__main__":
    main()
