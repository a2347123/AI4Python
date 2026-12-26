"""第 8 章：列表推导式（以及字典推导式、集合推导式、生成器表达式）。

推导式：用一种更简洁的写法，从已有序列「推导」出一个新序列。
运行：py examples/ch08_function_advanced/03_comprehensions.py
"""


def main() -> None:
    nums = [1, 2, 3, 4, 5]

    # ---------- 1. 普通循环 vs 列表推导式 ----------
    doubled = []
    for n in nums:
        doubled.append(n * 2)
    print(doubled)
    # 列表推导式：上面三行的简写
    print([n * 2 for n in nums])
    print(list(map(lambda n: n * 2, nums)))  # 用 map 也可以

    # ---------- 2. 带条件的列表推导式 ----------
    print([n for n in nums if n % 2 == 0])            # 筛选偶数：[2, 4]
    print([n * n for n in nums if n > 2])             # 先筛选再计算：[9, 16, 25]
    # 条件表达式写在前面：每个元素都要，但结果二选一
    print(["偶数" if n % 2 == 0 else "奇数" for n in nums])
    # 双重条件
    print([n for n in range(1, 31) if n % 2 == 0 and n % 3 == 0])

    # ---------- 3. 嵌套循环：扁平化二维列表 ----------
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flat = [x for row in matrix for x in row]
    print(flat)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]
    # 等价于：
    # for row in matrix:
    #     for x in row:
    #         flat.append(x)

    # ---------- 4. 字典推导式 ----------
    names = ["张三", "李四", "王五"]
    scores = [88, 95, 72]
    score_map = {name: score for name, score in zip(names, scores)}
    print(score_map)
    print({name: score for name, score in score_map.items() if score >= 80})
    print({k: v for v, k in score_map.items()})  # 反转 key 和 value
    print({n: n**2 for n in range(1, 5)})

    # ---------- 5. 集合推导式 ----------
    print({n % 3 for n in range(10)})  # {0, 1, 2}：自动去重

    # ---------- 6. 生成器表达式（第 11 章会细讲） ----------
    # 把小括号换成中括号，就是生成器表达式：不会一次算出全部结果，用到时才计算
    gen = (n * n for n in nums)
    print(type(gen))        # <class 'generator'>
    print(list(gen))        # [1, 4, 9, 16, 25]
    print(sum(n * n for n in nums))  # 55：函数只接收一个参数时，可省略一层括号

    # 注意：Python 没有「元组推导式」，(x for x in ...) 得到的是生成器


if __name__ == "__main__":
    main()
