"""第 3 章：字面量、变量、常量与标识符命名规则。

运行：py examples/ch03_core_basics/01_literals_variables.py
"""


def main() -> None:
    # ---------- 1. 字面量 ----------
    # 字面量：代码中直接写出来的固定值，比如字符串、数字
    print("张三", 18, 65.2)
    print("李四", 22, 74.6)

    # ---------- 2. 变量 ----------
    # 变量：给数据起个名字，通过 = 把右边的值赋给左边的变量名
    name = "张三"
    age = 18
    weight = 65.2
    print(name, age, weight)

    # 变量的值可以修改：后一次赋值会覆盖前一次
    weight = 64.2
    print(f"{name} 减肥后的体重：{weight}")

    # 一次给多个变量赋值
    x, y, z = 1, 2, 3
    print(x, y, z)

    # 交换两个变量的值（Python 特有的写法，不需要中间变量）
    x, y = y, x
    print("交换后：", x, y)

    # ---------- 3. 常量 ----------
    # Python 没有真正的常量语法，约定「全大写 + 下划线」的变量名表示常量，不要随意修改
    ADULT_AGE = 18
    MONTHS_IN_YEAR = 12
    MAX_USERS = 1200
    print(ADULT_AGE, MONTHS_IN_YEAR, MAX_USERS)

    # ---------- 4. 标识符命名规则 ----------
    # 由字母、数字、下划线组成；不能以数字开头；不能是 Python 关键字；区分大小写
    user_name = "张三"
    user2 = "可以包含数字"
    _private = "下划线开头也可以"
    print(user_name, user2, _private)

    # 以下是非法命名，去掉注释会直接报 SyntaxError：
    # 2name = "张三"      # 不能以数字开头
    # user-name = "张三"  # 不能包含减号
    # class = "张三"      # class 是关键字
    # user name = "张三"  # 不能包含空格

    # 常见命名风格：
    #   变量 / 函数：小写 + 下划线（snake_case），如 user_name、get_age
    #   类：大驼峰（PascalCase），如 StudentInfo
    #   常量：全大写 + 下划线，如 MAX_USERS


if __name__ == "__main__":
    main()
