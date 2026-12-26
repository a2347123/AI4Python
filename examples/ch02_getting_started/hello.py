"""第 2 章：初识 Python —— 第一个 Python 程序。

运行方式（在仓库根目录执行）：
    py examples/ch02_getting_started/hello.py

也可以进入 Python 交互式命令行后，逐行输入下面的 print 语句。
"""

# 单行注释：以 # 开头，Python 解释器会忽略这一行

# print() 是内置的输出函数，把内容打印到屏幕上
print("Hello, Python!")
print("你好，尚硅谷！")

# 一次打印多个内容，用逗号分隔，默认以空格分隔
print("Python", "V3.0", "学习笔记")

# sep 参数：多个内容之间的分隔符；end 参数：结尾字符（默认是换行符 \n）
print("2026", "12", "26", sep="-")
print("第一行", end=" | ")
print("第二行")

# 三引号字符串可以直接换行，常用来写多行文本
print(
    """
学习 Python 的第一步：
1. 安装解释器
2. 写出第一个 print
3. 坚持每天写代码
"""
)
