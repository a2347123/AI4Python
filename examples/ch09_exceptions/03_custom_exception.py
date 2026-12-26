"""第 9 章：自定义异常类。

做法：定义一个继承自 Exception（或它的子类）的类，通常只需要写 __init__ 保存有用信息。
运行：py examples/ch09_exceptions/03_custom_exception.py
"""


class InsufficientBalanceError(Exception):
    """余额不足异常。"""

    def __init__(self, balance: float, amount: float) -> None:
        self.balance = balance
        self.amount = amount
        # 调用父类 Exception 的 __init__，把错误信息传进去
        super().__init__(f"余额不足：当前余额 {balance:.2f} 元，需要 {amount:.2f} 元")


class InvalidAmountError(ValueError):
    """金额不合法（继承 ValueError，方便按值错误统一处理）。"""


class BankAccount:
    def __init__(self, owner: str, balance: float = 0) -> None:
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise InvalidAmountError(f"取款金额必须大于 0，当前输入：{amount}")
        if amount > self.balance:
            raise InsufficientBalanceError(self.balance, amount)
        self.balance -= amount
        return self.balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise InvalidAmountError(f"存款金额必须大于 0，当前输入：{amount}")
        self.balance += amount
        return self.balance


def main() -> None:
    account = BankAccount("张三", 50)

    # 1. 余额不足：捕获自定义异常，并读取它携带的数据
    try:
        account.withdraw(100)
    except InsufficientBalanceError as exc:
        print("捕获余额不足异常：", exc)
        print("还差：", exc.amount - exc.balance, "元")

    # 2. 金额不合法：自定义异常继承自 ValueError，既可以用自己的类型捕获，也可以用 ValueError
    try:
        account.withdraw(-10)
    except InsufficientBalanceError:
        print("余额不足（不会执行）")
    except ValueError as exc:
        print("捕获 ValueError（子类 InvalidAmountError）：", exc)

    # 3. 正常流程：try / else / finally
    try:
        balance = account.withdraw(20)
    except InsufficientBalanceError as exc:
        print("取款失败：", exc)
    else:
        print("取款成功，余额：", balance)
    finally:
        print("当前余额：", account.balance)

    print("异常类的继承关系：", [cls.__name__ for cls in InsufficientBalanceError.__mro__])


if __name__ == "__main__":
    main()
