"""第 13 章：进程池 ProcessPoolExecutor（复用固定数量的进程，避免频繁创建/销毁进程）。

运行：py examples/ch13_concurrency/03_process_pool.py
"""

import os
import time
from concurrent.futures import ProcessPoolExecutor, as_completed


def square(n: int) -> tuple[int, int]:
    """计算平方：返回 (n, n*n) 和子进程 pid。"""
    time.sleep(0.1)  # 模拟耗时任务
    return n * n


def who_am_i(_: int) -> int:
    """返回执行本任务的子进程 pid。"""
    time.sleep(0.1)
    return os.getpid()


def divide(a: float, b: float) -> float:
    return a / b


def main() -> None:
    print("主进程 pid =", os.getpid())

    # ---------- 1. map：把任务分发给进程池，按输入顺序返回结果 ----------
    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(square, [1, 2, 3, 4]))
    cost = time.perf_counter() - start
    print("map 结果（保持顺序）：", results, f"，耗时 {cost:.2f} 秒")
    # 4 个任务各 0.1 秒，用 3 个进程：约 0.2 秒（而不是顺序执行的 0.4 秒）

    # ---------- 2. 验证真的用了多个进程 ----------
    with ProcessPoolExecutor(max_workers=3) as pool:
        pids = set(pool.map(who_am_i, range(6)))
    print("执行任务的子进程 pid 集合：", pids, "（进程被复用了）")

    # ---------- 3. submit + as_completed：谁先完成就先拿谁的结果 ----------
    with ProcessPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(square, n) for n in (10, 20, 30)]
        done = []
        for future in as_completed(futures):
            done.append(future.result())
        print("as_completed 拿到结果的顺序（不是提交顺序）：", done)

    # ---------- 4. 任务中抛出的异常，会在 future.result() 时重新抛出 ----------
    with ProcessPoolExecutor(max_workers=2) as pool:
        future_ok = pool.submit(divide, 10, 2)
        future_bad = pool.submit(divide, 10, 0)
        print("正常任务：", future_ok.result())
        try:
            future_bad.result()
        except ZeroDivisionError as exc:
            print("异常任务：捕获到", type(exc).__name__, exc)


if __name__ == "__main__":
    main()
