"""第 13 章：线程池 ThreadPoolExecutor、GIL 全局解释器锁、多进程 vs 多线程的选择。

何时用哪种？
    - I/O 密集型（网络请求、读写文件、等待数据库）：多线程 / 协程，因为等待时 GIL 会被释放；
    - CPU 密集型（大量计算）：多进程，绕过 GIL，利用多核 CPU。
运行：py examples/ch13_concurrency/05_thread_pool_and_gil.py
"""

import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


def io_task(seconds: float) -> str:
    """I/O 密集型任务：大部分时间在等待。"""
    time.sleep(seconds)
    return f"完成 {seconds:.1f}s"


def cpu_task(n: int) -> int:
    """CPU 密集型任务：一直占用 CPU 做计算。"""
    total = 0
    for i in range(n):
        total += i * i
    return total


def main() -> None:
    task_count = 4

    # ---------- 1. I/O 密集型：线程池可以大幅缩短总耗时 ----------
    start = time.perf_counter()
    for _ in range(task_count):
        io_task(0.2)
    sequential = time.perf_counter() - start

    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=task_count) as pool:
        list(pool.map(io_task, [0.2] * task_count))
    threaded = time.perf_counter() - start
    print(f"I/O 密集型 {task_count} 个任务：顺序 {sequential:.2f}s，线程池 {threaded:.2f}s")

    # ---------- 2. CPU 密集型：GIL 限制下，线程池无法加速 ----------
    # GIL（Global Interpreter Lock，全局解释器锁）：
    # CPython 同一时刻只允许一个线程执行 Python 字节码，
    # 所以 CPU 密集型任务用多线程无法利用多核，甚至因为切换开销稍慢。
    n = 2_000_000
    start = time.perf_counter()
    for _ in range(task_count):
        cpu_task(n)
    sequential_cpu = time.perf_counter() - start

    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=task_count) as pool:
        list(pool.map(cpu_task, [n] * task_count))
    threaded_cpu = time.perf_counter() - start
    print(f"CPU 密集型 {task_count} 个任务：顺序 {sequential_cpu:.2f}s，线程池 {threaded_cpu:.2f}s")

    # ---------- 3. CPU 密集型：进程池可以真正并行（但有创建进程的开销） ----------
    # 说明：本例的计算量偏小，Windows 上创建子进程的开销占比很高，
    # 所以进程池的优势不明显；真实任务计算量越大，多核并行的加速越明显。
    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=task_count) as pool:
        results = list(pool.map(cpu_task, [n] * task_count))
    process_cpu = time.perf_counter() - start
    print(f"CPU 密集型 {task_count} 个任务：进程池 {process_cpu:.2f}s")
    print("进程池结果校验：", results == [cpu_task(n)] * task_count)


if __name__ == "__main__":
    main()
