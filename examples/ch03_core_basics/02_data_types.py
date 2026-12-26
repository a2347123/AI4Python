"""第 3 章：数据类型（整型、浮点型、字符串、布尔、None）与格式化输出。

运行：py examples/ch03_core_basics/02_data_types.py
"""


def main() -> None:
    # ---------- 1. 使用 type() 查看数据类型 ----------
    name = "张三"
    age = 18
    weight = 72.5
    is_student = True
    address = None
    print(type(name))        # <class 'str'>
    print(type(age))         # <class 'int'>
    print(type(weight))      # <class 'float'>
    print(type(is_student))  # <class 'bool'>
    print(type(address))     # <class 'NoneType'>

    # ---------- 2. 整型 int ----------
    num = 10_000_000  # 数字中的下划线只是分隔符，方便阅读，等价于 10000000
    print(num)
    print(3**2, 2**3)  # 幂运算：9 8

    # ---------- 3. 浮点型 float ----------
    price = 120.0
    speed_of_sound = 3.4e2  # 科学计数法：3.4 × 10^2 = 340.0
    one_mg = 1e-3           # 1 × 10^-3 = 0.001
    print(price, speed_of_sound, one_mg)
    # 二进制浮点数存在精度误差
    print(0.1 + 0.2)              # 0.30000000000000004
    print(round(0.1 + 0.2, 2))    # 0.3

    # ---------- 4. 字符串 str ----------
    # 四种定义方式：单引号、双引号、三单引号、三双引号（后两种可以跨行）
    s1 = '单引号字符串'
    s2 = "双引号字符串"
    s3 = '''三单引号字符串
可以跨行'''
    s4 = """三双引号字符串
也可以跨行"""
    print(s1, s2, s3, s4, sep="\n")

    # 字符串拼接与重复
    print("Py" + "thon")
    print("ab" * 3)

    # 转义字符
    print('在单引号中使用 \' 表示单引号本身')
    print("路径：D:\\nice")       # \\ 表示一个反斜杠
    print("第一行\n第二行")        # \n 换行
    print("姓名\t性别\t年龄")      # \t 水平制表符
    print("helloo\b")              # \b 删除前一个字符
    print("67%\r68%")              # \r 回车到行首，覆盖输出

    # ---------- 5. 格式化输出 ----------
    name, gender, weight, age = "张三", "男", 65.2, 12
    print("我叫" + name + "，我是" + gender + "生")
    # 方式一：% 占位符（%s 字符串，%d 整数，%f 浮点数）
    print("我叫%s，我是%s生，体重%f，年龄%d" % (name, gender, weight, age))
    # 方式二：f-string（推荐，可读性最好）
    print(f"我叫{name}，我是{gender}生，体重{weight}，年龄{age}")
    # 占位符精度控制
    print("%-6.1f|" % weight)  # 最少占 6 位、左对齐、保留 1 位小数
    print(f"{weight:.1f}")     # 保留 1 位小数
    print(f"{weight:>8.2f}")   # 右对齐，占 8 位，保留 2 位小数

    # ---------- 6. 布尔类型与 None ----------
    a, b = True, False
    c = 5 > 3
    print(type(a), a, b, c)
    # bool 是 int 的子类型：True 为 1，False 为 0
    print(int(True), int(False), True + True)
    # None：空值 / 无值，类型是 NoneType，布尔值为 False
    print(type(None), bool(None))


if __name__ == "__main__":
    main()
