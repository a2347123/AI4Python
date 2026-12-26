"""第 9 章：异常处理（try / except / else / finally）、raise 与异常传递。

运行：py examples/ch09_exceptions/02_try_except.py
"""


# ---------- 1. 异常传递机制：当前函数不处理，就向上传递给调用者 ----------
def level3() -> None:
    print("  进入 level3")
    raise ValueError("level3 出错了")  # 没有 try，异常会向上抛


def level2() -> None:
    print(" 进入 level2")
    level3()  # 异常会穿过 level2 继续向上抛
    print(" 这段代码不会执行")


def level1() -> None:
    print("进入 level1")
    try:
        level2()
    except ValueError as exc:
        print("在 level1 捕获到异常：", exc)


# ---------- 2. 手动抛出异常 raise ----------
def set_age(age: int) -> int:
    if not 0 <= age <= 150:
        raise ValueError(f"年龄不合法：{age}")
    return age


def main() -> None:
    # ---------- 3. 捕获指定类型的异常，并获取异常信息 ----------
    try:
        int("abc")
    except ValueError as exc:
        print("捕获 ValueError：", exc)

    # ---------- 4. 多个 except（只会执行第一个匹配的） ----------
    def risky(kind: str) -> None:
        if kind == "value":
            int("abc")
        elif kind == "zero":
            10 / 0
        elif kind == "type":
            "abc" + 1  # type: ignore[operator]

    for kind in ("value", "zero", "type", "ok"):
        try:
            if kind == "ok":
                print("  没有异常，正常执行")
            else:
                risky(kind)
        except ValueError:
            print("  ValueError：不是合法的整数")
        except ZeroDivisionError:
            print("  ZeroDivisionError：除数不能为 0")
        except TypeError:
            print("  TypeError：类型不匹配")

    # ---------- 5. 一个 except 捕获多种异常 ----------
    for value in ("abc", None):
        try:
            print(int(value))  # type: ignore[arg-type]
        except (ValueError, TypeError) as exc:
            print(f"{value!r} 转换失败：{type(exc).__name__}: {exc}")

    # ---------- 6. 完整写法：try / except / else / finally ----------
    def divide(a: float, b: float) -> None:
        try:
            result = a / b
        except ZeroDivisionError as exc:
            print(f"  except：{a} / {b} 出错 -> {exc}")
        else:
            # 没有发生异常时执行
            print(f"  else：{a} / {b} = {result}")
        finally:
            # 无论有没有异常都会执行（常用于释放资源、关闭文件）
            print("  finally：本次计算结束")

    print("完整结构演示：")
    divide(10, 2)
    divide(10, 0)

    # ---------- 7. 捕获所有异常（谨慎使用） ----------
    try:
        1 / 0
    except Exception as exc:  # Exception 是所有普通异常的父类
        print("捕获 Exception：", type(exc).__name__, exc)
        # 如果只想记录日志、不想吞掉错误，可以重新抛出：
        # raise

    # ---------- 8. 异常的继承关系 ----------
    # ZeroDivisionError 的父类是 ArithmeticError，再往上是 Exception
    try:
        1 / 0
    except ArithmeticError as exc:
        print("用父类 ArithmeticError 也能捕获：", type(exc).__name__)
    print("ZeroDivisionError 的父类：", ZeroDivisionError.__mro__[1].__name__)

    # ---------- 9. 手动抛出异常 ----------
    try:
        set_age(-5)
    except ValueError as exc:
        print("手动抛出：", exc)
    print("合法年龄：", set_age(18))

    # raise ... from ...：把原始异常和新异常关联起来
    try:
        try:
            int("abc")
        except ValueError as exc:
            raise RuntimeError("解析输入失败") from exc
    except RuntimeError as exc:
        print("新异常：", exc, "；原因：", type(exc.__cause__).__name__)

    # ---------- 10. 异常传递演示 ----------
    level1()


if __name__ == "__main__":
    main()
