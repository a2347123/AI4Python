"""第 6 章：列表（list）—— 定义、下标、增删改查、常用方法、遍历。

运行：py examples/ch06_containers/01_list.py
"""


def main() -> None:
    # ---------- 1. 定义列表 ----------
    scores = [88, 95, 56, 72]
    names = ["张三", "李四", "王五"]
    mixed = ["张三", 18, 65.2, True]      # 元素类型可以不同
    nested = [["张三", 18], ["李四", 22]]  # 列表可以嵌套
    empty = []                            # 空列表
    print(scores, names, mixed, nested, empty)

    # ---------- 2. 下标（索引）：从 0 开始，负数表示从后往前数 ----------
    print(names[0], names[2])     # 张三 王五
    print(names[-1], names[-2])   # 王五 李四
    print(nested[0][1])           # 18：先取第 0 个元素，再取它的第 1 个元素
    # print(names[10])  # IndexError：下标越界

    # ---------- 3. 增 ----------
    nums = [10, 20, 30]
    nums.append(40)         # 尾部追加一个元素
    nums.insert(1, 15)      # 在下标 1 的位置插入
    nums.extend([50, 60])   # 依次追加另一个可迭代对象里的元素
    print("新增后：", nums)  # [10, 15, 20, 30, 40, 50, 60]

    # ---------- 4. 删 ----------
    nums = [10, 20, 30, 40, 20]
    last = nums.pop()       # 删除并返回最后一个元素
    print("pop() 删除：", last, nums)      # 20 [10, 20, 30, 40]
    first = nums.pop(0)     # 删除并返回指定下标的元素
    print("pop(0) 删除：", first, nums)    # 10 [20, 30, 40]
    nums.remove(20)         # 删除第一次出现的指定值（不返回）
    print("remove(20) 后：", nums)          # [30, 40]
    del nums[0]             # del 关键字：按位置删除
    print("del 后：", nums)                 # [40]
    nums.clear()            # 清空列表
    print("clear 后：", nums)               # []

    # ---------- 5. 改 ----------
    fruits = ["苹果", "香蕉", "橙子"]
    fruits[1] = "葡萄"             # 按下标修改
    fruits[0:2] = ["西瓜", "梨"]   # 按下标切片批量修改
    print("修改后：", fruits)       # ['西瓜', '梨', '葡萄']

    # ---------- 6. 查 ----------
    scores = [88, 95, 56, 72, 95]
    print(scores[0], scores[-1])         # 按下标查
    print(scores.index(95))              # 1：第一次出现的下标
    print(scores.count(95))              # 2：出现的次数
    print(95 in scores, 100 in scores)   # True False

    # ---------- 7. 列表常用方法 ----------
    nums = [3, 1, 4, 1, 5, 9, 2]
    nums.sort()                    # 原地排序（默认升序），会改变原列表
    print("sort() 后：", nums)
    nums.sort(reverse=True)        # 降序
    print("降序：", nums)
    msgs = ["banana", "apple", "cherry"]
    msgs.sort(key=len)             # 按字符串长度排序
    print("按长度排序：", msgs)
    nums.reverse()                 # 原地反转
    print("reverse() 后：", nums)
    backup = nums.copy()           # 复制一份新列表
    backup.append(100)
    print("原列表不受影响：", len(nums), len(backup))

    # ---------- 8. 列表常用内置函数 ----------
    data = [3, 1, 4, 1, 5]
    print(len(data), max(data), min(data), sum(data))  # 5 5 1 14
    new_sorted = sorted(data)      # 返回新列表，不改变原列表
    print("sorted()：", new_sorted, "原列表：", data)
    print(sorted(data, reverse=True))

    # ---------- 9. 遍历列表 ----------
    names = ["张三", "李四", "王五"]
    i = 0
    while i < len(names):          # while + 下标
        print(f"while: {i} -> {names[i]}")
        i += 1
    for name in names:             # for 直接取元素
        print(f"for: {name}")
    for i in range(len(names)):    # for + range + 下标
        print(f"range: {i} -> {names[i]}")
    for i, name in enumerate(names, start=1):  # enumerate：同时拿到编号和元素
        print(f"enumerate: 第 {i} 个是 {name}")

    # ---------- 10. 列表的特点 ----------
    # 有序（有下标）、可重复、可修改（增删改）、可以存放任意类型的数据


if __name__ == "__main__":
    main()
