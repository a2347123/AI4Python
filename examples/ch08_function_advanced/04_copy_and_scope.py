"""第 8 章：浅拷贝 vs 深拷贝；四种作用域（LEGB）。

运行：py examples/ch08_function_advanced/04_copy_and_scope.py
"""

import copy

# ---------- 作用域演示用的全局变量 ----------
x = "全局变量 x"
level = "全局"


def read_global() -> None:
    """函数内部可以直接读取全局变量（Global）。"""
    print("  函数内读取全局变量：", x, level)


def shadow_global() -> None:
    """函数内部赋值，会创建局部变量，不会影响全局变量。"""
    x = "局部变量 x"  # 注意：这行让 x 变成局部变量
    print("  函数内的局部变量：", x)


def modify_global() -> None:
    """使用 global 声明后，才能修改全局变量。"""
    global level
    level = "被函数修改的全局"
    print("  函数内修改：", level)


def enclosing_demo() -> None:
    """Enclosing 外层作用域：嵌套函数可以读取外层函数的变量。"""
    outer_var = "外层函数的变量"

    def inner() -> None:
        print("  内层函数读取外层变量（Enclosing）：", outer_var)

    inner()


def main() -> None:
    # ---------- 1. 直接赋值：两个变量指向同一个对象 ----------
    a = [1, 2, [3, 4]]
    b = a
    b.append(5)
    print("直接赋值：", a, "和 b 是同一个对象？", a is b)  # True

    # ---------- 2. 浅拷贝：只复制「最外层」，嵌套的可变对象仍是共享的 ----------
    a = [1, 2, [3, 4]]
    b = a.copy()      # 或者 copy.copy(a)、a[:]
    b.append(5)       # 修改最外层：互不影响
    b[2].append(99)   # 修改里层的列表：两个列表都会变！
    print("浅拷贝后 a：", a)
    print("浅拷贝后 b：", b)
    print("最外层是不同对象：", a is not b, "；里层是同一个对象：", a[2] is b[2])

    # ---------- 3. 深拷贝：递归复制每一层，完全独立 ----------
    a = [1, 2, [3, 4]]
    b = copy.deepcopy(a)
    b.append(5)
    b[2].append(99)
    print("深拷贝后 a：", a)   # [1, 2, [3, 4]]：完全不受影响
    print("深拷贝后 b：", b)   # [1, 2, [3, 4, 99], 5]

    # 不可变对象（数字、字符串、元组）做深拷贝时会直接复用，不会真的复制
    s = "hello"
    print("不可变对象：", copy.deepcopy(s) is s)

    # ---------- 4. 四种作用域：Local -> Enclosing -> Global -> Built-in ----------
    read_global()      # 读到全局
    shadow_global()    # 函数内是局部
    print("函数外仍然是全局：", x)
    modify_global()
    print("函数外看到被修改后的全局：", level)
    enclosing_demo()
    print("内建作用域（Built-in）的变量：", len("abc"))  # len 来自内置命名空间


if __name__ == "__main__":
    main()
