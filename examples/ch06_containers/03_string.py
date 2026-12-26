"""第 6 章：字符串（str）—— 常用方法、内置函数、遍历。

运行：py examples/ch06_containers/03_string.py
"""


def main() -> None:
    # 字符串的特点：有序（有下标）、不可修改（每次"修改"其实都是生成新字符串）
    text = "Hello, Python"
    print(text[0], text[-1], text[0:5])  # H n Hello

    # ---------- 1. 查找 ----------
    msg = "abc abc001 abc"
    print(msg.find("abc"))          # 0：第一次出现的下标
    print(msg.find("abc", 1))       # 4：从下标 1 开始找
    print(msg.rfind("abc"))         # 11：最后一次出现的下标
    print(msg.find("xyz"))          # -1：找不到
    print(msg.index("abc"))         # 0：找不到会抛 ValueError
    print(msg.count("abc"))         # 3：统计出现次数
    print("abc" in msg, "xyz" not in msg)

    # ---------- 2. 修改（返回新字符串，原字符串不变） ----------
    s = "  Hello Python  "
    print(repr(s.strip()))       # 'Hello Python'：去掉两端空白
    print(repr(s.lstrip()))      # 'Hello Python  '：去掉左侧空白
    print(repr(s.rstrip()))      # '  Hello Python'：去掉右侧空白
    print(s.replace("Python", "World"))   # 替换
    print("hello".upper())       # HELLO
    print("HELLO".lower())       # hello
    print("hello world".title())  # Hello World：每个单词首字母大写
    print("hello".capitalize())  # Hello：只有首字母大写

    # ---------- 3. 拆分与拼接 ----------
    data = "张三,李四,王五"
    names = data.split(",")      # 按逗号拆成列表
    print(names)                 # ['张三', '李四', '王五']
    print("-".join(names))       # 用 - 把列表拼成字符串：张三-李四-王五
    print("a b  c".split())      # 不传参数：按任意空白拆分
    print("line1\nline2\nline3".splitlines())  # 按行拆分

    # ---------- 4. 判断类方法 ----------
    print("abc".startswith("a"), "abc".endswith("bc"))  # True True
    print("123".isdigit(), "abc".isalpha(), "abc123".isalnum())  # True True True
    print("   ".isspace(), "abc".islower(), "ABC".isupper())     # True True True

    # ---------- 5. 格式化（复习第 3 章） ----------
    name, score = "张三", 92.5
    print(f"{name} 的成绩是 {score:.1f} 分")
    print("{} 的成绩是 {:.1f} 分".format(name, score))
    print("%s 的成绩是 %.1f 分" % (name, score))

    # ---------- 6. 遍历字符串 ----------
    for ch in "Python":
        print(ch, end=" ")
    print()
    for i, ch in enumerate("ab"):
        print(f"{i}->{ch}", end=" ")
    print()


if __name__ == "__main__":
    main()
