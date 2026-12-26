"""第 7 章：权限控制（封装）与魔法方法。

运行：py examples/ch07_oop/04_encapsulation_magic_methods.py
"""


class BankAccount:
    """银行账户：演示三种访问权限与 property。"""

    bank_name = "尚硅谷银行"   # 公开属性：任何地方都能访问

    def __init__(self, owner: str, balance: float, password: str) -> None:
        self.owner = owner
        self._balance = balance       # 受保护属性（单下划线）：约定「仅内部使用」，但语法上仍能访问
        self.__password = password    # 私有属性（双下划线）：类外部不能直接访问

    # 读方法（getter）：用 @property 把方法「变成属性」，访问时不用加括号
    @property
    def balance(self) -> float:
        return self._balance

    # 写方法（setter）：赋值时做校验，防止写入非法数据
    @balance.setter
    def balance(self, value: float) -> None:
        if value < 0:
            raise ValueError("余额不能为负数")
        self._balance = value

    def verify(self, password: str) -> bool:
        return password == self.__password

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("存款金额必须大于 0")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self._balance:
            raise ValueError("余额不足")
        self._balance -= amount


class Vector:
    """二维向量：演示常用魔法方法（双下划线开头和结尾的方法）。"""

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __str__(self) -> str:
        """str() / print() 时调用：给用户看的字符串。"""
        return f"({self.x}, {self.y})"

    def __repr__(self) -> str:
        """在交互式命令行直接输入对象、或 repr() 时调用：给开发者看的字符串。"""
        return f"Vector({self.x!r}, {self.y!r})"

    def __add__(self, other: "Vector") -> "Vector":
        """v1 + v2 时调用。"""
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vector") -> "Vector":
        return Vector(self.x - other.x, self.y - other.y)

    def __eq__(self, other: object) -> bool:
        """v1 == v2 时调用。"""
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)


class Playlist:
    """歌单：演示 __len__ / __getitem__ / __contains__。"""

    def __init__(self, songs: list[str]) -> None:
        self.songs = songs

    def __len__(self) -> int:
        return len(self.songs)

    def __getitem__(self, index: int) -> str:
        return self.songs[index]

    def __contains__(self, song: object) -> bool:
        return song in self.songs


def main() -> None:
    account = BankAccount("张三", 1000, "123456")
    print(account.owner, account._balance, account.balance)  # 单下划线仍可直接访问
    # print(account.__password)  # AttributeError：私有属性在类外部不能直接访问

    # 双下划线私有属性会被「名称改写」为 _类名__属性名
    print("名称改写后仍可访问（不推荐）：", account._BankAccount__password)
    print("密码校验：", account.verify("123456"), account.verify("000000"))

    # 通过 property 赋值，会自动触发 setter 的校验
    account.balance = 2000
    print("修改后的余额：", account.balance)
    try:
        account.balance = -100
    except ValueError as exc:
        print("赋值失败：", exc)

    account.deposit(500)
    account.withdraw(300)
    print("存取款后的余额：", account.balance)

    # ---------- 魔法方法 ----------
    v1 = Vector(1, 2)
    v2 = Vector(3, 4)
    print(v1)              # (1, 2)：调用 __str__
    print(repr(v1))        # Vector(1, 2)：调用 __repr__
    print(v1 + v2)         # (4, 6)：调用 __add__
    print(v2 - v1)         # (2, 2)：调用 __sub__
    print(v1 == Vector(1, 2), v1 == v2)  # True False：调用 __eq__

    playlist = Playlist(["晴天", "稻香", "七里香"])
    print(len(playlist))             # 3：调用 __len__
    print(playlist[0], playlist[-1])  # 调用 __getitem__
    print("稻香" in playlist)         # True：调用 __contains__


if __name__ == "__main__":
    main()
