"""第 13 章：线程（threading.Thread）—— 创建、共享变量与锁、继承 Thread。

进程是资源分配的基本单位，线程是 CPU 调度的基本单位；同一进程内的线程共享内存。
运行：py examples/ch13_concurrency/04_thread_basics.py
"""

import threading
import time

counter = 0
unsafe_counter = 0


def speak(count: int) -> None:
    for i in range(1, count + 1):
        print(f"  [说话线程 {threading.current_thread().name}] 说话 {i}", flush=True)
        time.sleep(0.2)


def study(count: int) -> None:
    for i in range(1, count + 1):
        print(f"  [学习线程 {threading.current_thread().name}] 学习 {i}", flush=True)
        time.sleep(0.2)


def increase(times: int) -> None:
    """没有加锁：读-改-写之间可能被切换到别的线程，导致计数变少。"""
    global unsafe_counter
    for _ in range(times):
        current = unsafe_counter
        time.sleep(0.0005)  # 模拟耗时：让其他线程有机会插进来
        unsafe_counter = current + 1


def increase_safe(times: int, lock: threading.Lock) -> None:
    """加锁：同一时刻只有一个线程能进入 with 代码块。"""
    global counter
    for _ in range(times):
        with lock:
            counter += 1


class TicketWindow(threading.Thread):
    """继承 Thread：多窗口售票，用锁保证不会卖出同一张票。"""

    def __init__(self, name: str, remaining: list[int], lock: threading.Lock) -> None:
        super().__init__(name=name)
        self.remaining = remaining  # 用列表装剩余票数：线程间共享同一个可变对象
        self.lock = lock

    def run(self) -> None:
        while True:
            with self.lock:
                if self.remaining[0] <= 0:
                    print(f"  [{self.name}] 没票了，下班", flush=True)
                    return
                ticket = self.remaining[0]
                self.remaining[0] -= 1
            print(f"  [{self.name}] 卖出第 {ticket} 号票", flush=True)
            time.sleep(0.01)


def main() -> None:
    print("主线程：", threading.current_thread().name)

    # ---------- 1. 创建并启动线程 ----------
    t1 = threading.Thread(target=speak, kwargs={"count": 3}, name="说话线程")
    t2 = threading.Thread(target=study, args=(3,), name="学习线程")
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print("两个子线程都结束了")

    # ---------- 2. 线程共享变量：不加锁的竞态问题 ----------
    times = 100
    threads = [threading.Thread(target=increase, args=(times,)) for _ in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(f"不用锁：2 个线程各加 {times} 次，结果 = {unsafe_counter}（期望 {2 * times}）")

    # ---------- 3. 加锁保证正确 ----------
    global counter
    counter = 0
    lock = threading.Lock()
    threads = [threading.Thread(target=increase_safe, args=(50_000, lock)) for _ in range(2)]
    start = time.perf_counter()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    cost = time.perf_counter() - start
    print(f"使用锁：2 个线程各加 50000 次，结果 = {counter}，耗时 {cost:.3f} 秒")

    # ---------- 4. RLock（可重入锁）：同一个线程可以多次获取同一把锁 ----------
    rlock = threading.RLock()

    def reentrant() -> None:
        with rlock:
            with rlock:  # 普通 Lock 这样写会死锁，RLock 不会
                print("  RLock 可以重入")

    reentrant()

    # ---------- 5. 继承 Thread 创建线程 ----------
    remaining = [10]                # 10 张票（所有窗口共享同一个列表）
    shared_lock = threading.Lock()  # 所有窗口必须共用同一把锁，锁才起作用
    windows = [TicketWindow(f"窗口{i}", remaining, shared_lock) for i in range(1, 4)]
    for w in windows:
        w.start()
    for w in windows:
        w.join()
    print("票卖完了吗：", remaining[0] == 0)


if __name__ == "__main__":
    main()
