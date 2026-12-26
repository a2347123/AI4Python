"""第 6 章：集合（set）—— 定义、增删、常用方法、数学运算。

特点：无序（没有下标）、元素不重复、可修改。
运行：py examples/ch06_containers/05_set.py
"""


def main() -> None:
    # ---------- 1. 定义集合 ----------
    nums = {1, 2, 3, 3, 2, 1}
    print(nums)                       # {1, 2, 3}：自动去重
    fruits = set(["苹果", "香蕉", "苹果"])  # 用 set() 把其他容器转成集合
    print(fruits)
    empty = set()                     # 空集合必须用 set()；{} 是空字典！
    print(empty, type(empty))

    # 快速去重：把列表转成集合，再转回列表
    scores = [88, 95, 56, 88, 95]
    print(list(set(scores)))

    # ---------- 2. 增删 ----------
    books = {"Python 入门", "算法图解"}
    books.add("数据结构")              # 新增一个元素
    books.update(["操作系统", "网络"])  # 新增多个元素
    print(books)
    books.remove("算法图解")           # 删除指定元素，不存在会报 KeyError
    books.discard("不存在的书")        # 删除指定元素，不存在也不报错
    print(books)
    item = books.pop()                 # 随机删除并返回一个元素（因为无序）
    print("pop 取出：", item)
    books.clear()                      # 清空
    print(books)

    # ---------- 3. 常用方法 ----------
    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}
    print(len(a), 3 in a, 9 in a)
    print(a.union(b))             # 并集
    print(a.intersection(b))      # 交集
    print(a.difference(b))        # 差集：在 a 中但不在 b 中
    print(a.issubset({1, 2, 3, 4, 5}))  # 子集判断
    print(a.isdisjoint({7, 8}))   # 是否没有交集

    # ---------- 4. 集合的数学运算（运算符写法） ----------
    print(a | b)   # 并集：{1, 2, 3, 4, 5, 6}
    print(a & b)   # 交集：{3, 4}
    print(a - b)   # 差集：{1, 2}
    print(a ^ b)   # 对称差集：只在其中一个集合里的元素 {1, 2, 5, 6}

    # ---------- 5. 遍历（顺序不固定） ----------
    for x in {1, 2, 3}:
        print(x, end=" ")
    print()

    # 不可变集合 frozenset：可以作为字典的 key
    fs = frozenset([1, 2, 3])
    print(fs, {fs: "不可变集合"})


if __name__ == "__main__":
    main()
