"""第 10 章：常用标准库模块巡礼。

标准库：Python 安装时自带的模块，不需要 pip 安装，import 就能用。
运行：py examples/ch10_modules_packages/03_stdlib_tour.py
"""

import copy
import math
import os

# 内置模块（built-in，直接编译进解释器，没有 __file__）和非内置模块（有 .py 源码文件）
import platform
import random
import sys
import tempfile
import time
from datetime import datetime


def main() -> None:
    # ---------- 1. sys：解释器相关信息 ----------
    print("Python 版本：", sys.version.split()[0])
    print("Python 解释器路径：", sys.executable)
    print("sys 是内置模块吗：", "sys" in sys.builtin_module_names)
    print("math 是内置模块吗：", "math" in sys.builtin_module_names)
    print("platform 模块文件：", platform.__file__)

    # ---------- 2. math：数学计算 ----------
    print(math.pi)
    print(math.sqrt(16))     # 4.0
    print(math.ceil(2.1))    # 3：向上取整
    print(math.floor(2.9))   # 2：向下取整
    print(round(2.5), round(3.5))  # 2 4：Python 的 round 是「四舍六入五成双」

    # ---------- 3. random：随机数 ----------
    random.seed(42)  # 固定随机种子，让每次运行的结果一样（方便观察）
    print("随机整数：", random.randint(1, 100))
    print("随机选一个：", random.choice(["张三", "李四", "王五"]))
    cards = [1, 2, 3, 4, 5]
    random.shuffle(cards)  # 洗牌（就地打乱）
    print("洗牌后：", cards)
    print("随机抽 3 个不重复的：", random.sample(range(1, 50), 3))

    # ---------- 4. time / datetime：时间 ----------
    start = time.perf_counter()
    time.sleep(0.1)  # 休眠 0.1 秒
    print(f"休眠 0.1 秒，实际耗时 {time.perf_counter() - start:.2f} 秒")
    print("当前时间戳：", round(time.time()))
    now = datetime.now()
    print("当前时间：", now.strftime("%Y-%m-%d %H:%M:%S"))
    print(now.year, now.month, now.day, now.hour, now.minute)
    print("2026-12-26 是星期几（0=周一）：", datetime(2026, 12, 26).weekday())

    # ---------- 5. copy：拷贝 ----------
    data = [[1, 2], [3, 4]]
    print("浅拷贝：", copy.copy(data))
    print("深拷贝：", copy.deepcopy(data))

    # ---------- 6. os：操作系统 / 文件目录 ----------
    print("当前工作目录：", os.getcwd())
    print("路径拼接：", os.path.join("data", "users.txt"))
    print("路径是否存在：", os.path.exists("data"))
    with tempfile.TemporaryDirectory() as tmp:  # 临时目录，退出 with 后自动清理
        target = os.path.join(tmp, "demo", "sub")
        os.makedirs(target)  # 递归创建多级目录
        print("创建多层目录：", os.path.isdir(target))
        print("临时目录的内容：", os.listdir(tmp))


if __name__ == "__main__":
    main()
