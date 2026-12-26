"""第 6 章：字典（dict）—— 定义、增删改查、常用方法、遍历。

特点：以「键值对 key: value」的形式存储，通过 key 查找 value（查找速度快）。
运行：py examples/ch06_containers/06_dict.py
"""


def main() -> None:
    # ---------- 1. 定义字典 ----------
    student = {"name": "张三", "age": 18, "weight": 65.2}
    empty = {}                       # 空字典
    nested = {                      # 嵌套字典
        "张三": {"age": 18, "city": "北京"},
        "李四": {"age": 22, "city": "上海"},
    }
    print(student, empty, nested)
    print(nested["李四"]["city"])    # 上海

    # ---------- 2. 查 ----------
    student = {"name": "张三", "age": 18}
    print(student["name"])          # 张三
    print(student.get("age"))       # 18
    print(student.get("score"))     # None：key 不存在时不报错
    print(student.get("score", 0))  # 0：不存在时返回指定的默认值
    # print(student["score"])       # KeyError：key 不存在会报错
    print("name" in student, "score" in student)

    # ---------- 3. 增 / 改 ----------
    student["score"] = 95           # key 不存在：新增
    student["age"] = 19             # key 已存在：修改
    print(student)
    student.update({"city": "北京", "age": 20})  # 批量增改
    student.setdefault("gender", "男")           # key 不存在时才新增
    print(student)

    # ---------- 4. 删 ----------
    removed = student.pop("score")   # 删除并返回对应的值
    print("pop 删除：", removed)
    del student["city"]              # del 按 key 删除
    student.pop("不存在的 key", None)  # 不存在时返回默认值，不报错
    print(student)

    # ---------- 5. 常用方法 ----------
    scores = {"语文": 88, "数学": 95, "英语": 76}
    print(scores.keys())      # 所有 key
    print(scores.values())    # 所有 value
    print(scores.items())     # 所有键值对（元组形式）
    print(list(scores.keys()))
    print(list(scores.values()))

    # ---------- 6. 遍历 ----------
    for key in scores:                       # 直接遍历得到的是 key
        print(f"{key} -> {scores[key]}")
    for key, value in scores.items():        # 同时遍历 key 和 value（推荐）
        print(f"{key}: {value}")
    for value in scores.values():
        print(value, end=" ")
    print()

    # ---------- 7. 字典推导式（第 8 章还会细讲） ----------
    squares = {x: x**2 for x in range(1, 6)}
    print(squares)
    # 小练习：交换 key 和 value
    print({v: k for k, v in scores.items()})


if __name__ == "__main__":
    main()
