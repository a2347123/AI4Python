"""第 5 章：全局作用域与局部作用域、global 关键字。

运行：py examples/ch05_functions/03_scope.py
"""

# 全局变量：定义在函数外面，程序开始时创建，整个程序都可以访问
a = 100
b = 200
n = 100


def test_local() -> None:
    """局部变量：在函数内部定义，只在函数内部有效。"""
    c = "尚硅谷"
    d = "你好啊"
    print("  函数内访问全局变量 a、b：", a, b)
    print("  函数内访问局部变量 c、d：", c, d)


def test_global() -> None:
    """使用 global 关键字：在函数内修改全局变量。"""
    global a
    a = 300
    print("  函数内修改后的 a：", a)


def test_shadow() -> None:
    """没有声明 global 时，在函数内对同名变量赋值只会创建新的局部变量。"""
    global b
    # 下面这行如果取消注释，局部变量 b 会「遮蔽」全局变量 b
    # b = 999
    print("  函数内读取全局变量 b：", b)


def increment_global() -> None:
    global n
    n += 1
    print(f"  全局计数器 n = {n}")


def test_lifetime() -> None:
    """局部变量在函数调用时创建，函数结束后自动销毁。"""
    m = 100
    m += 1
    print(f"  每次调用都会重新从 100 开始，m = {m}")


def main() -> None:
    test_local()

    # 函数内部没有用 global 声明，所以调用 test_local 后全局变量不变
    print("函数外的全局变量 a、b：", a, b)

    # 局部变量 c、d 在函数结束后就不存在了：
    # print(c)  # NameError: name 'c' is not defined

    test_global()
    print("test_global() 之后函数外的 a：", a)

    test_shadow()

    # 全局变量在程序运行期间一直存在
    for _ in range(3):
        increment_global()
    print("函数外的 n：", n)

    test_lifetime()
    test_lifetime()


if __name__ == "__main__":
    main()
