"""第 13 章：进程间通信与进程锁（进程不共享变量、Lock、Queue、Pipe）。

每个进程都有自己独立的内存空间，所以进程之间默认「不共享变量」；
需要共享数据时，要用 Value / Lock / Queue / Pipe 等进程间通信（IPC）工具。

运行：py examples/ch13_concurrency/02_process_communication.py
"""

import os
import queue
import time
from multiprocessing import Lock, Pipe, Process, Queue, Value

shared_count = 0


def change_global() -> None:
    """子进程修改的是「自己那份」全局变量，父进程看不到。"""
    global shared_count
    shared_count = 100
    print(f"  [子进程 pid={os.getpid()}] 把 shared_count 改成了 {shared_count}", flush=True)


def add_without_lock(counter, times: int) -> None:
    for _ in range(times):
        current = counter.value       # 读
        time.sleep(0.0005)             # 模拟读和写之间的耗时
        counter.value = current + 1    # 写回：可能覆盖掉别的进程刚写入的值


def add_with_lock(counter, lock, times: int) -> None:
    for _ in range(times):
        with lock:                     # 同一时刻只允许一个进程进入临界区
            current = counter.value
            time.sleep(0.0005)
            counter.value = current + 1


def producer(q, count: int) -> None:
    for i in range(count):
        q.put(f"消息{i}")
        print(f"  [生产者] 放入 消息{i}", flush=True)
        time.sleep(0.1)
    q.put(None)  # 结束标记：告诉消费者没有更多数据了


def consumer(q) -> None:
    while True:
        item = q.get()
        if item is None:
            print("  [消费者] 收到结束标记，退出", flush=True)
            break
        print(f"  [消费者] 取出 {item}", flush=True)


def pipe_sender(conn) -> None:
    for i in range(1, 4):
        conn.send(f"管道消息{i}")
    conn.close()


def main() -> None:
    # ---------- 1. 进程之间不共享变量 ----------
    print("1. 进程之间不共享变量：")
    print("   创建子进程前，父进程 shared_count =", shared_count)
    p = Process(target=change_global)
    p.start()
    p.join()
    print("   子进程结束后，父进程 shared_count =", shared_count, "（没有被修改）")

    # ---------- 2. 进程锁 Lock + Value（共享内存） ----------
    print("2. 进程锁：")
    times = 50
    counter = Value("i", 0)  # 进程间共享的整数
    workers = [Process(target=add_without_lock, args=(counter, times)) for _ in range(2)]
    for w in workers:
        w.start()
    for w in workers:
        w.join()
    print(f"   不用锁：2 个进程各加 {times} 次，结果 = {counter.value}（期望 {2 * times}）")

    counter = Value("i", 0)
    lock = Lock()
    workers = [Process(target=add_with_lock, args=(counter, lock, times)) for _ in range(2)]
    for w in workers:
        w.start()
    for w in workers:
        w.join()
    print(f"   使用锁：2 个进程各加 {times} 次，结果 = {counter.value}（期望 {2 * times}）")

    # ---------- 3. Queue：基本用法 ----------
    print("3. Queue 基本用法：")
    q: Queue = Queue(3)  # 最多放 3 个元素
    print("   初始为空吗：", q.empty())
    q.put("A")
    q.put("B")
    q.put("C")
    print("   放满 3 个后：满了？", q.full(), "| 长度：", q.qsize())
    print("   取出：", q.get(), q.get(), "| 剩余长度：", q.qsize())
    print("   再取：", q.get(), "| 现在为空吗：", q.empty())
    try:
        q.get_nowait()  # 队列已空，不等待，直接抛异常
    except queue.Empty as exc:
        print("   队列空了还 get_nowait：", type(exc).__name__)

    q2: Queue = Queue(1)
    q2.put(1)
    try:
        q2.put(2, timeout=0.2)  # 队列已满，最多等 0.2 秒，超时抛 queue.Full
    except queue.Full as exc:
        print("   队列满了还 put(timeout=0.2)：", type(exc).__name__)

    # ---------- 4. 使用 Queue 实现进程通信（生产者-消费者） ----------
    print("4. Queue 实现进程通信：")
    q3: Queue = Queue()
    producer_p = Process(target=producer, args=(q3, 3))
    consumer_p = Process(target=consumer, args=(q3,))
    consumer_p.start()
    producer_p.start()
    producer_p.join()
    consumer_p.join()

    # ---------- 5. 使用 Pipe 实现进程通信 ----------
    print("5. Pipe 实现进程通信：")
    recv_conn, send_conn = Pipe(duplex=False)  # 第一个只能收，第二个只能发
    sender = Process(target=pipe_sender, args=(send_conn,))
    sender.start()
    for _ in range(3):
        print("   父进程收到：", recv_conn.recv())
    sender.join()
    print("   管道里还有数据吗：", recv_conn.poll())
    recv_conn.close()


if __name__ == "__main__":
    main()
